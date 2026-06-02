# 🛒 DataLens Analytics
> Pipeline ETL y Análisis SQL para cadena de retail.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2CA5E0?style=for-the-badge&logo=docker&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2C2D72?style=for-the-badge&logo=pandas&logoColor=white)

## 🎯 El Problema
El cliente maneja sus ventas en archivos sucios y con duplicados, lo que infla sus ingresos falsamente e impide descubrir cuáles son sus sucursales y productos realmente rentables.

## 💡 La Solución
Construcción de un pipeline local con Python y Docker para limpiar, normalizar y cargar 50.000 registros en PostgreSQL. Se aplicó SQL avanzado (CTEs y Window Functions) para responder preguntas críticas del negocio.

## 🏗️ Arquitectura
1. **Mocking**: Generación de 50k filas de datos sintéticos con nulos y duplicados reales.
2. **Transform**: Limpieza e imputación con Pandas (idempotente).
3. **Load**: Ingesta masiva en PostgreSQL (contenedor Docker) vía SQLAlchemy.
4. **Analytics**: Consultas analíticas automatizadas desde Python.

## 🚀 Cómo Usar
1. Levantar la base de datos: `docker-compose up -d`
2. Generar datos: `python src/generate_data.py`
3. Limpiar: `python src/clean_data.py`
4. Cargar a SQL: `python src/load_data.py`
5. Ver reportes: `python src/business_questions.py`