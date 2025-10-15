# See: https://containers.dev/ for devcontainer spec
FROM mcr.microsoft.com/vscode/devcontainers/python:0-3.11

# Install dependencies for google-cloud-sdk using recommended key handling
RUN apt-get update \
	&& apt-get install -y --no-install-recommends \
	   ca-certificates curl gnupg2 apt-transport-https lsb-release \
	&& mkdir -p /usr/share/keyrings \
	&& curl -fsSL https://packages.cloud.google.com/apt/doc/apt-key.gpg | gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg \
	&& echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] http://packages.cloud.google.com/apt cloud-sdk main" > /etc/apt/sources.list.d/google-cloud-sdk.list \
	&& apt-get update \
	&& apt-get install -y --no-install-recommends google-cloud-sdk \
	&& apt-get clean \
	&& rm -rf /var/lib/apt/lists/*

# Set working directory early
WORKDIR /workspace

# Optimize build cache by copying only requirements first
COPY requirements.txt /workspace/

# Ensure pip is up to date and install requirements
RUN python -m pip install --upgrade pip \
	&& python -m pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project files
COPY . /workspace

# Expose the app port
EXPOSE 8000

# Default command (you can override in terminal)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
