import pandas as pd

def ejecutar_limpieza():
    print("Iniciando limpieza de datos...")
    
    # 1. Leer datos crudos
    df = pd.read_csv('..\\data\\raw\\ventas_retail.csv')
    filas_iniciales = len(df)
    
    # 2. Eliminar duplicados
    df = df.drop_duplicates()
    
    # 3. Estandarizar texto de sucursales (ej: "PALERMO" -> "Palermo")
    df['sucursal'] = df['sucursal'].str.title()
    
    # 4. Reglas de negocio para Nulos
    # Si no hay cliente_id, es una venta "Consumidor Final"
    df['cliente_id'] = df['cliente_id'].fillna('Consumidor Final')
    
    # Si no hay precio_unitario, lo rellenamos con 0 para que no rompa las sumas
    df['precio_unitario'] = df['precio_unitario'].fillna(0)
    
    # 5. Guardar datos procesados
    ruta_salida = '..\\data\\processed\\ventas_limpias.csv'
    df.to_csv(ruta_salida, index=False)
    
    print(f"Limpieza terminada.")
    print(f"Filas iniciales: {filas_iniciales}")
    print(f"Filas finales: {len(df)}")
    print(f"Archivo guardado en: {ruta_salida}")

if __name__ == "__main__":
    ejecutar_limpieza()