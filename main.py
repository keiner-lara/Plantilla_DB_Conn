# main.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Importamos las funciones analíticas del loader
from db_loader import load_data_for_pandas, get_db_engine, get_total_ventas_por_producto 

# Configuración de visualización
sns.set_style("whitegrid")

def realizar_analisis_pandas(df: pd.DataFrame):
    """Realiza todos los retos de Pandas, calcula los KPIs y genera los gráficos."""
    
    if df is None or df.empty:
        print("No hay datos para analizar con Pandas.")
        return

    print("\n" + "="*50)
    print("      INICIANDO ANÁLISIS CON PANDAS Y VISUALIZACIÓN")
    print("="*50)

    # El cálculo de 'ingresos' y la conversión de 'fecha' se hace en db_loader.py, 
    # pero aseguramos la columna de fecha por si acaso:
    df['fecha'] = pd.to_datetime(df['fecha'])

    # -------------------------------------------------------------
    # Retos de Pandas
    # -------------------------------------------------------------
    
    # 1. ¿Qué categoría de producto tiene mayor margen de venta? (Mayor Ingreso Total)
    print("\n--- 1. Categoría con Mayor Margen de Venta (Ingreso Total) ---")
    margen_categoria = df.groupby('categoria')['ingresos'].sum().sort_values(ascending=False)
    print(margen_categoria.to_string())
    print(f"\nLa categoría con mayor ingreso total es: **{margen_categoria.index[0]}**")
    
    # 2. ¿Existen diferencias de consumo por género o ciudad?
    print("\n--- 2. Diferencias de Consumo por Género (Ingreso Promedio) ---")
    consumo_genero = df.groupby('genero')['ingresos'].mean().round(2).sort_values(ascending=False)
    print(consumo_genero.to_string())
    
    print("\n--- 2. Diferencias de Consumo por Ciudad (Ingreso Total) ---")
    consumo_ciudad = df.groupby('ciudad')['ingresos'].sum().sort_values(ascending=False)
    print(consumo_ciudad.to_string())
    
    # -------------------------------------------------------------
    # Cálculo de KPI's
    # -------------------------------------------------------------
    
    print("\n--- Cálculo de KPI's ---")
    
    # KPI 1. Ticket Promedio (Promedio de ingresos por venta única)
    ticket_promedio = df['ingresos'].mean().round(2)
    print(f"⭐ Ticket Promedio General: ${ticket_promedio:,.2f}")

    # KPI 2. Retención de Clientes (Simple: Clientes con más de una compra registrada)
    # Contamos cuántas transacciones (venta_id) tiene cada cliente_id
    compras_por_cliente = df.groupby('cliente_id')['venta_id'].nunique()
    
    clientes_repetidores = (compras_por_cliente > 1).sum()
    total_clientes_unicos = df['cliente_id'].nunique()
    
    if total_clientes_unicos > 0:
        tasa_retencion_simple = (clientes_repetidores / total_clientes_unicos) * 100
        print(f"👥 Clientes con compras repetidas: {clientes_repetidores} de {total_clientes_unicos}")
        print(f"⭐ Tasa de Retención Simple (Clientes Repetidores): {tasa_retencion_simple:.2f}%")
    else:
        print("No se puede calcular la retención: no hay clientes únicos.")


    # -------------------------------------------------------------
    # Retos: Graficar (Ventas Mensuales y Clientes Nuevos)
    # -------------------------------------------------------------
    
    print("\n--- Generando Visualizaciones ---")
    
    # Gráfico 1: Ventas Mensuales (Ingresos)
    ventas_mensuales = df.set_index('fecha').resample('M')['ingresos'].sum()
    
    plt.figure(figsize=(10, 6))
    ventas_mensuales.plot(kind='line', marker='o', color='skyblue')
    plt.title('Ventas Mensuales (Ingresos Totales)')
    plt.xlabel('Mes')
    plt.ylabel('Ingresos ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Gráfico 2: Clientes Nuevos por Mes
    # Encuentra la fecha de la primera compra para cada cliente
    primera_compra = df.groupby('cliente_id')['fecha'].min()
    # Cuenta cuántos clientes nuevos hubo en el mes de su primera compra
    clientes_nuevos_mes = primera_compra.dt.to_period('M').value_counts().sort_index()
    
    plt.figure(figsize=(10, 6))
    clientes_nuevos_mes.plot(kind='bar', color='lightcoral')
    plt.title('Clientes Nuevos por Mes (Primera Compra)')
    plt.xlabel('Mes')
    plt.ylabel('Número de Clientes Nuevos')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


# --- Bloque principal (Se mantiene la estructura que teníamos) ---

if __name__ == "__main__":
    
    engine = get_db_engine()
    
    if engine:
        
        # --- Parte 1: Ejecutar Retos SQL ---
        print("\n" + "="*50)
        print("      RESULTADOS DE RETOS SQL (Ejecutados en PostgreSQL)")
        print("="*50)
        
        # Ejemplo: Total de ventas por producto (Primer reto SQL)
        df_ventas_producto = get_total_ventas_por_producto(engine)
        if df_ventas_producto is not None:
            print("\nReto SQL: Total de ventas (ingresos) por producto (Top 5):")
            print(df_ventas_producto.head().to_string(index=False)) 
        
        # --- Parte 2: Análisis Profundo con Pandas y Visualización ---
        
        # Cargar el dataset base completo para el análisis en memoria
        df_analisis = load_data_for_pandas(engine)
        
        # Ejecutar el análisis y visualización de Pandas
        realizar_analisis_pandas(df_analisis) 
            
    print("\nProceso finalizado.")