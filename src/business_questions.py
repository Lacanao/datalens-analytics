import pandas as pd
from sqlalchemy import create_engine

# Apagamos la notación científica globalmente en Pandas
pd.options.display.float_format = '{:,.2f}'.format

def responder_preguntas():
    DATABASE_URL = "postgresql://admin:martinc13@localhost:5432/datalens_db"
    engine = create_engine(DATABASE_URL)
    
    # Escribimos nuestra query usando una CTE
    query_top_sucursales = """
    WITH ventas_por_sucursal AS (
        SELECT 
            sucursal,
            COUNT(1) as total_operaciones,
            SUM(precio_unitario * cantidad) as ingresos_totales
        FROM fact_ventas
        WHERE tipo = 'Venta' -- filtramos devoluciones
        GROUP BY sucursal
    )
    SELECT 
        sucursal,
        ROUND(ingresos_totales::numeric, 2) as ingresos_totales,
        ROUND((ingresos_totales / total_operaciones)::numeric, 2) as ticket_promedio
    FROM ventas_por_sucursal
    ORDER BY ingresos_totales DESC
    LIMIT 3;
    """
    
    # Ejecutamos la query y la guardamos en un DataFrame para verla mejor formateada
    df_resultado = pd.read_sql(query_top_sucursales, engine)
    
    print("🏆 TOP 3 SUCURSALES POR INGRESO:")
    print("-" * 50)
    print(df_resultado.to_string(index=False))
    print("-" * 50)

def producto_estrella_por_sucursal():
    DATABASE_URL = "postgresql://admin:martinc13@localhost:5432/datalens_db"
    engine = create_engine(DATABASE_URL)
    
    query_ranking = """
    WITH ventas_producto_sucursal AS (
        -- Paso 1: Agrupamos ventas por sucursal y producto
        SELECT 
            sucursal,
            producto,
            SUM(precio_unitario * cantidad) as total_ventas
        FROM fact_ventas
        WHERE LOWER(tipo) = 'venta'
        GROUP BY sucursal, producto
    ),
    ranking_productos AS (
        -- Paso 2: Pegamos el sticker de ranking a cada producto DENTRO de su sucursal
        SELECT 
            sucursal,
            producto,
            total_ventas,
            RANK() OVER (PARTITION BY sucursal ORDER BY total_ventas DESC) as puesto
        FROM ventas_producto_sucursal
    )
    -- Paso 3: Filtramos solo a los ganadores
    SELECT * FROM ranking_productos 
    WHERE puesto = 1;
    """
    
    df_ranking = pd.read_sql(query_ranking, engine)
    
    print("\n⭐ PRODUCTO ESTRELLA POR SUCURSAL:")
    print("-" * 50)
    print(df_ranking.to_string(index=False))
    print("-" * 50)

if __name__ == "__main__":
    responder_preguntas()
    producto_estrella_por_sucursal()