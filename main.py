from fastapi import FastAPI, UploadFile, File, HTTPException
from google.cloud import firestore
from models import Empleado
from typing import List
import os
import pandas as pd
import io

# ======================================
# CONFIGURACIÓN DE FIRESTORE
# ======================================
# Coloca tu archivo de credenciales JSON en la raíz del proyecto: serviceAccountKey.json
# Alternativamente, usa otra ruta y configura la variable de entorno GOOGLE_APPLICATION_CREDENTIALS
if "GOOGLE_APPLICATION_CREDENTIALS" not in os.environ:
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "serviceAccountKey.json"

db = firestore.Client()
empleados_ref = db.collection("empleados")

# ======================================
# INICIALIZAR APP
# ======================================
app = FastAPI(title="API Empleados - Firestore + FastAPI")

# ======================================
# CRUD BÁSICO
# ======================================

@app.get("/empleados", response_model=List[Empleado])
def listar_empleados():
    empleados = [ {**doc.to_dict(), "id": doc.id} for doc in empleados_ref.stream() ]
    return empleados

@app.get("/empleados/{id}")
def obtener_empleado(id: str):
    doc = empleados_ref.document(id).get()
    if not doc.exists:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    return {**doc.to_dict(), "id": doc.id}

@app.post("/empleados")
def crear_empleado(empleado: Empleado):
    doc_ref = empleados_ref.document()
    data = empleado.dict(exclude_unset=True)
    # Remove id if provided so Firestore generates its own id
    data.pop("id", None)
    doc_ref.set(data)
    return {"id": doc_ref.id, **data}

@app.put("/empleados/{id}")
def actualizar_empleado(id: str, empleado: Empleado):
    doc_ref = empleados_ref.document(id)
    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    data = empleado.dict(exclude_unset=True)
    data.pop("id", None)
    doc_ref.update(data)
    return {"id": id, **data}

@app.delete("/empleados/{id}")
def eliminar_empleado(id: str):
    doc_ref = empleados_ref.document(id)
    if not doc_ref.get().exists:
        raise HTTPException(status_code=404, detail="Empleado no encontrado")
    doc_ref.delete()
    return {"message": "Empleado eliminado"}

# ======================================
# CARGAR CSV MASIVO
# ======================================

@app.post("/empleados/upload-csv")
async def cargar_empleados_csv(file: UploadFile = File(...)):
    try:
        content = await file.read()
        # Attempt to decode with pandas (handles different encodings)
        df = pd.read_csv(io.BytesIO(content))

        # Normalizar nombres de columnas a minúsculas y sin espacios
        df.columns = [c.strip() for c in df.columns]

        columnas_requeridas = [
            "soporte", "apellido", "cargo", "correo",
            "departamento", "fechaIngreso", "idEmpleado",
            "nombre", "salario", "telefono"
        ]
        for col in columnas_requeridas:
            if col not in df.columns:
                raise HTTPException(status_code=400, detail=f"Falta la columna '{col}' en el CSV")

        # Insertar en Firestore en batch
        batch = db.batch()
        for _, row in df.iterrows():
            data = row.to_dict()
            # Convertir nan a None
            cleaned = {k: (None if pd.isna(v) else v) for k,v in data.items()}
            doc_ref = empleados_ref.document()
            batch.set(doc_ref, cleaned)
        batch.commit()

        return {"mensaje": f"{len(df)} empleados cargados correctamente"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
