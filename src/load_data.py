import pandas as pd
from sqlalchemy import create_engine

def cargar_datos():
    print("Iniciando la carga de datos a PostgreSQL...")
    
    # 1. Leer los datos limpios
    df = pd.read_csv('..\\data\\processed\\ventas_limpias.csv')
    
    # 2. Configurar la cadena de conexión usando las credenciales del docker-compose
    # formato: postgresql://USER:PASSWORD@HOST:PORT/DATABASE
    DATABASE_URL = "postgresql://admin:martinc13@localhost:5432/datalens_db"
    
    # 3. Crear el motor de conexión
    engine = create_engine(DATABASE_URL)
    
    # 4. Inyectar los datos en bloques para máxima velocidad
    print("Inyectando filas en la base de datos... (esto puede tardar unos segundos)")
    df.to_sql(
        name='fact_ventas', # Nombre de la tabla destino
        con=engine, # Conexión al motor de PostgreSQL
        if_exists='replace', # Reemplaza la tabla si ya existe
        index=False, # No incluir el índice del DataFrame como columna
        chunksize=10000 # Envía de a 10.000 filas por tanda
    )
    
    print("¡Ingesta completada con éxito!")
    print("Tabla 'fact_ventas' creada y poblada.")

if __name__ == "__main__":
    cargar_datos()