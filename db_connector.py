# db_connector.py

import os
import psycopg2
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

class DBConnector:
    """
    Clase para manejar la conexión a la base de datos PostgreSQL.
    """

    def __init__(self):
        """
        Inicializa la clase cargando los parámetros de conexión desde
        las variables de entorno.
        """
        self.host = os.getenv("DB_HOST")
        self.database = os.getenv("DB_NAME")
        self.user = os.getenv("DB_USER")
        self.password = os.getenv("DB_PASS")
        self.port = os.getenv("DB_PORT")
        self.conn = None # Conexión
        self.cursor = None # Cursor

    def connect(self):
        """
        Establece la conexión a la base de datos.
        """
        try:
            # Intentar la conexión usando psycopg2
            self.conn = psycopg2.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            # Crear un cursor para ejecutar comandos SQL
            self.cursor = self.conn.cursor()
            print("✅ Conexión a la base de datos exitosa.")
        except psycopg2.Error as e:
            print(f"❌ Error al conectar a la base de datos: {e}")
            # En caso de error, la conexión (self.conn) y el cursor (self.cursor) serán None

    def disconnect(self):
        """
        Cierra el cursor y la conexión de la base de datos.
        """
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            print("🚪 Conexión a la base de datos cerrada.")

    def execute_query(self, query, params=None):
        """
        Ejecuta una consulta SQL y retorna los resultados (si los hay).

        Args:
            query (str): La consulta SQL a ejecutar.
            params (tuple, optional): Parámetros para la consulta (para prevenir inyección SQL).
        
        Returns:
            list: Lista de tuplas con los resultados de la consulta, o None en caso de error/no resultados.
        """
        if not self.conn or not self.cursor:
            print("⚠️ Conexión no establecida. Intenta llamar a connect() primero.")
            return None
        
        try:
            self.cursor.execute(query, params)
            
            # Si la consulta es de selección (SELECT), retorna los resultados
            if query.strip().upper().startswith("SELECT"):
                results = self.cursor.fetchall()
                return results
            
            # Para consultas de modificación (INSERT, UPDATE, DELETE), 
            # hacemos commit para guardar los cambios
            self.conn.commit()
            print("✨ Consulta ejecutada y cambios guardados (commit).")
            return True # Opcional: retornar True para indicar éxito en la modificación
            
        except psycopg2.Error as e:
            print(f"❌ Error al ejecutar la consulta: {e}")
            self.conn.rollback() # Revertir la transacción en caso de error
            return None # Retorna None en caso de fallo

    # Usar un Context Manager (opcional pero recomendado)
    def __enter__(self):
        """Permite usar la clase con la sintaxis 'with'."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Asegura que la conexión se cierre al salir del bloque 'with'."""
        self.disconnect()
        # Si hubo una excepción dentro del bloque 'with', la propagamos (retorna False)
        # Si no hubo excepción, retorna True.
        return False if exc_type else True