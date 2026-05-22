# Usamos una imagen ligera oficial de Python
FROM python:3.11-slim

# Instalamos dependencias del sistema necesarias para compilar ciertas librerías si fuera necesario
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Establecemos el directorio de trabajo dentro del contenedor
WORKDIR /code

# Copiamos primero el archivo de requerimientos para aprovechar la caché de Docker
COPY ./requirements.txt /code/requirements.txt

# Instalamos las dependencias de Python
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copiamos el resto del código del proyecto
COPY . .

# Exponemos el puerto estándar que usan los servicios en la nube
EXPOSE 10000

# Comando para arrancar Uvicorn en producción apuntando al puerto asignado por la nube
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "10000"]