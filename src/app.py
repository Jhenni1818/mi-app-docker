import os
import mysql.connector
from flask import Flask

app = Flask(__name__)

#Configuración de la base de datos
db_config = {
    'host': os.environ.get('MYSQL_HOST', 'db'),
    'user': os.environ.get('MYSQL_USER', 'root'),
    'password': os.environ.get('MYSQL_PASSWORD', 'example'),
    'database': os.environ.get('MYSQL_DB', 'testdb'),
}

@app.route('/')
def hola_mundo():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return f"¡Hola Mundo! Estoy conectada a MYSQL versión {version}"
    except Exception as e:
        return f"Error al conectar con MYSQL: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
