# Imagen base oficial de Python (ligera)
FROM python:3.11-alpine

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias primero para aprovechar caché de Docker
COPY requirements.txt .

# Instalar dependencias sin caché de pip
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY app.py .

# Exponer el puerto de Flask
EXPOSE 5000

# Ejecutar la aplicación
CMD ["python", "app.py"]
