# db_loader.py (Actualizado)

import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_engine():
    """Crea y retorna un motor de conexión SQLAlchemy usando variables de entorno."""
    # (El código para crear el motor de conexión sigue igual)
    HOST = os.getenv("DB_HOST")
    NAME = os.getenv("DB_NAME")
    USER = os.getenv("DB_USER")
    PASS = os.getenv("DB_PASS")
    PORT = os.getenv("DB_PORT")
    db_url = f"postgresql+psycopg2://{USER}:{PASS}@{HOST}:{PORT}/{NAME}"
    try:
        engine = create_engine(db_url)
        print("✅ Motor de conexión SQLAlchemy creado exitosamente.")
        return engine
    except Exception as e:
        print(f"❌ Error al crear el motor de conexión: {e}")
        return None

def load_data_for_pandas(engine):
    """
    Carga el dataset completo (JOIN de las 3 tablas) para el análisis en Pandas.
    Esta es la consulta que trae la mayor cantidad de datos.
    """
    if not engine:
        return None
    
    query_completa = """
    SELECT
        v.id AS venta_id,
        v.fecha,
        v.cantidad,
        c.id AS cliente_id,
        c.nombre AS cliente_nombre,
        c.ciudad,
        c.edad,
        c.genero,
        p.nombre AS producto_nombre,
        p.categoria,
        p.precio
    FROM ventas v
    JOIN clientes c ON v.cliente_id = c.id
    JOIN productos p ON v.producto_id = p.id;
    """
    try:
        df = pd.read_sql_query(query_completa, engine)
        df['ingresos'] = df['cantidad'] * df['precio'] # Cálculo de Ingresos en Python
        df['fecha'] = pd.to_datetime(df['fecha'])
        print(f"📊 DataFrame principal cargado con {len(df)} filas.")
        return df
    except Exception as e:
        print(f"❌ Error al cargar el DataFrame principal: {e}")
        return None

def get_total_ventas_por_producto(engine):
    """Reto SQL: Total de ventas (ingresos) por producto."""
    if not engine: return None
    
    query = """
    SELECT 
        p.nombre AS producto, 
        SUM(v.cantidad * p.precio) AS ingreso_total
    FROM ventas v 
    JOIN productos p ON v.producto_id = p.id 
    GROUP BY p.nombre 
    ORDER BY ingreso_total DESC;
    """
    try:
        return pd.read_sql_query(query, engine)
    except Exception as e:
        print(f"❌ Error al obtener Total de Ventas por Producto: {e}")
        return None