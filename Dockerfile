# Dockerfile

# 1. IMAGEN BASE: Elegimos una imagen oficial de Python ligera.
# python:3.10-slim asegura que tenemos Python y herramientas esenciales sin ser demasiado pesada.
FROM python:3.10-slim

# 2. DIRECTORIO DE TRABAJO: Establece la carpeta principal dentro del contenedor.
# Todo lo que hagamos (copiar, ejecutar) se hará dentro de esta carpeta.
WORKDIR /app

# 3. INSTALAR DEPENDENCIAS: Copiamos el archivo de requerimientos y las instalamos.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. PREPARAR DATOS Y CÓDIGO: Copiamos los archivos de datos y los scripts Python.
# Nota: Copiamos toda la carpeta 'data' y todos los archivos .py de la raíz (load_data.py por ahora).
COPY data /app/data
COPY *.py .

# 5. COMANDO DE EJECUCIÓN: Este comando se completará cuando tengamos lista la API (main.py).
# Por ahora, queda comentado, pero indica dónde va la instrucción de inicio (FastAPI).
# CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]