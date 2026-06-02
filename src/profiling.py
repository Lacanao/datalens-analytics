import pandas as pd

def analizar_datos_crudos():
    # Leemos el archivo
    df = pd.read_csv('..\\data\\raw\\ventas_retail.csv')
    
    print("=== RADIOGRAFÍA DEL DATASET ===")
    print(f"Filas totales: {len(df)}")
    print(f"Filas duplicadas: {df.duplicated().sum()}")
    
    print("\n--- Valores Nulos ---")
    nulos = df.isna().sum()
    print(nulos[nulos > 0])
    
    print("\n--- Problemas de Formato (Sucursales) ---")
    # Vemos los valores únicos de la columna sucursal para cazar errores tipográficos
    print(df['sucursal'].value_counts())

if __name__ == "__main__":
    analizar_datos_crudos()