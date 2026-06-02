import pandas as pd
import numpy as np
from faker import Faker

fake = Faker('es_AR') # Para generar datos en español de Argentina
np.random.seed(42) # Para reproducibilidad

n = 50000 # Generar datos sintéticos (50k filas)

df = pd.DataFrame(
    {
        'fecha': pd.date_range(start='2022-01-01', periods=n, freq='h'), # Fechas horarias desde el 1 de enero de 2022
        'sucursal': np.random.choice(['Palermo','Belgrano','Caballito','Flores','Quilmes','La Plata','Rosario','Córdoba'], size=n), # Sucursales de Argentina
        'producto': np.random.choice(['Electro','Ropa','Alimentos','Hogar','Deportes'], size=n), # Categorías de productos
        'cantidad': np.random.randint(1, 30, size=n), # Cantidad entre 1 y 30
        'precio_unitario': np.random.choice([np.nan, *np.random.uniform(100, 50000, 200)], size=n), # Introducir algunos valores nulos
        'tipo': np.random.choice(['Venta','Devolución'], size=n, p=[0.8, 0.2]), # Mayormente ventas (80%80), algunas devoluciones (20%)
        'cliente_id': [fake.uuid4()[:8] if np.random.random() > 0.1 else None for _ in range(n)], # Generar IDs de cliente, con un 10% de valores nulos
        'vendedor': [fake.name() if np.random.random() > 0.1 else None for _ in range(n)] # Generar nombres de vendedores, con un 10% de valores nulos
    }
)

# Introducimos problemas de calidad para simular un dataset realista

df.loc[df.sample(frac=0.03).index, 'sucursal'] = df['sucursal'].str.upper().sample(len(df)*3//100, replace=True).values[:len(df.loc[df.sample(frac=0.03).index])] # 3% de sucursales en mayúsculas

df = pd.concat([df, df.sample(500)]) # Agregar 500 filas duplicadas para simular registros repetidos

# Guardar el dataset en un archivo CSV

df.to_csv('..\\data\\raw\\ventas_retail.csv', index=False)

print(f"Dataset generado y guardado en 'data\\raw\\ventas_retail.csv': {len(df)} filas, {len(df.columns)} columnas")