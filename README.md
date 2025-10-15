# FastAPI + Firestore - Empleados (Dev Container)

## Qué incluye
- API FastAPI con CRUD para la colección `empleados` en Firestore
- Endpoint para subir CSV y cargar múltiples empleados: `POST /empleados/upload-csv`
- Dev Container configurado para VS Code (Python 3.11) e instalación del Google Cloud SDK
- Ejemplo `empleados.csv`

## Instrucciones rápidas

1. Coloca tu archivo de credenciales `serviceAccountKey.json` en la raíz del proyecto.
2. Abre el proyecto en VS Code y selecciona "Reopen in Container" cuando aparezca la notificación del Dev Container.
3. En la terminal del contenedor, instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecuta la aplicación:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```
5. Abre `http://localhost:8000/docs` para usar la API.

## Nota sobre Google Cloud SDK
El `Dev Container` instala el Google Cloud SDK para que puedas usar `gcloud` dentro del contenedor. Si prefieres no usarlo, edita el archivo `.devcontainer/Dockerfile`.

