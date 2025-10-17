# 📊 Análisis de Ventas con PostgreSQL y Python

Este proyecto demuestra un flujo de trabajo de **Análisis de Datos** completo, conectando una base de datos **PostgreSQL** con scripts de **Python** (Pandas) para realizar consultas analíticas, calcular KPIs y generar visualizaciones. Utiliza buenas prácticas como la modularización del código y la gestión de credenciales a través de variables de entorno (`.env`).

---

## Estructura Proyecto
```
Archivo/
├── main.py
├── db_connector.py
├── db_loader.py
├── requirements.txt
├── README.md 
└── .env
```


## 🚀 Cómo Poner a Correr el Proyecto

Sigue estos pasos para configurar el entorno y ejecutar el análisis en tu máquina local.

### 1. Requisitos Previos

Asegúrate de tener instalado:

1.  **Python 3.x**
2.  **PostgreSQL Server** (Corriendo en `localhost` por defecto, puerto `5432`).
3.  **Cliente SQL** (ej. pgAdmin, DBeaver) para la configuración inicial de la base de datos.

### 2. Configuración del Entorno y Dependencias

Abre tu terminal en la carpeta raíz del proyecto y sigue estos comandos:

| Paso | Comando (Linux/macOS) | Comando (Windows) | Descripción |
| :--- | :--- | :--- | :--- |
| **Crear Entorno** | `python3 -m venv venv` | `python -m venv venv` | Crea un entorno virtual. |
| **Activar Entorno** | `source venv/bin/activate` | `.\venv\Scripts\activate` | Aísla las dependencias del sistema. |
| **Instalar Dependencias** | `pip install -r requirements.txt` | `pip install -r requirements.txt` | Instala `pandas`, `psycopg2`, `sqlalchemy`, etc. |

### 3. Configuración de la Base de Datos

#### A. Crear Base de Datos

Crea tu propia base de datos en tu servidor PostgreSQL local (ej. `nombre_de_tu_base_de_datos`).

#### B. Insertar Esquema y Datos

Ejecuta el script SQL de **creación de tablas** (`clientes`, `productos`, `ventas`) e **inserción de datos** en tu cliente SQL (pgAdmin, psql, etc.).

#### C. Crear archivo `.env`

Crea un archivo llamado **`.env`** en la raíz del proyecto para almacenar tus credenciales de forma segura, de tal forma, no dejaras expuesta informacion sensible.

```ini
# .env

DB_HOST=localhost
DB_NAME=nombre_de_tu_base_de_datos 
DB_USER=tu_usuario_postgres
DB_PASS=tu_contraseña_postgres
DB_PORT=5432

```

```ini
# Ejecuta el archivo main.py para ver el analisís
python main.py
```

## Consultas SQL Analíticas

### 1. Top 5 Clientes con Mayor Gasto

```sql
SELECT
    p.nombre AS producto,
    SUM(v.cantidad * p.precio) AS ingreso_total
FROM
    ventas v
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    p.nombre
ORDER BY
    ingreso_total DESC;
```


### 2. Total gasto por cliente
```sql
SELECT
    c.nombre AS cliente,
    SUM(v.cantidad * p.precio) AS monto_total_gastado
FROM
    ventas v
JOIN
    clientes c ON v.cliente_id = c.id
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    c.nombre
ORDER BY
    monto_total_gastado DESC
LIMIT 5;
```

### 3. Ticket promedio por cliente
``` sql
SELECT
    c.nombre AS cliente,
    ROUND(CAST(SUM(v.cantidad * p.precio) AS NUMERIC) / COUNT(DISTINCT v.id), 2) AS ticket_promedio
FROM
    ventas v
JOIN
    clientes c ON v.cliente_id = c.id
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    c.nombre
ORDER BY
    ticket_promedio DESC;
```

### 4. Producto mas vendido por categoria
```sql
WITH ProductosRankeados AS (
    SELECT
        p.categoria,
        p.nombre AS producto,
        SUM(v.cantidad) AS total_vendido,
        ROW_NUMBER() OVER (PARTITION BY p.categoria ORDER BY SUM(v.cantidad) DESC) AS rango
    FROM
        ventas v
    JOIN
        productos p ON v.producto_id = p.id
    GROUP BY
        p.categoria, p.nombre
)
SELECT
    categoria,
    producto,
    total_vendido
FROM
    ProductosRankeados
WHERE
    rango = 1;
```

### 5. Ventas por mes durante el ultimo año
```sql
SELECT
    DATE_TRUNC('month', fecha) AS mes,
    SUM(v.cantidad * p.precio) AS ventas_mensuales
FROM
    ventas v
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    mes
ORDER BY
    mes;
```



