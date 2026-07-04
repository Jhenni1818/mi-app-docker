#Imagen base de Python
FROM python:3.9-slim

# Estableciendo el directorio de trabajo
WORKDIR /app

# Copio el archivo de dependencias e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# Se copia el codigo fuente dentro del contenedor
COPY src/ /app

# Exponemos el puerto en el que la aplicación correrá
EXPOSE 5000

# Comando para ejecutar la aplicación
CMD ["python", "app.py"]