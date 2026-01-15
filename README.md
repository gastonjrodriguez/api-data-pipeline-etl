# API Data Pipeline (ETL)

Pipeline en Python que consume una API, transforma datos de órdenes y genera outputs en formato Parquet, incluyendo datasets particionados para analisis.

## Objetivos del proyecto

- Extraer datos desde una API REST
- Transformar y enriquecer órdenes de ecommerce
- Validar calidad básica de datos
- Guardar los resultados listos para analisis

## Arquitectura

**ETL Batch**
- Extract: Llamada HTTP con reintentos y manejo de errores
- Transform: Limpieza, tipado y enriquecimiento de datos
- Load: Persistencia en Parquet (particionado y consolidado)

## Requisitos

- Python 3.9+
- Librerias:
  - requests
  - pandas
  - pyarrow (o fastparquet)
  - python-dotenv

```bash
pip install requests pandas pyarrow python-dotenv
```

## Configuracion

Archivo `config.py` en el root del proyecto, que toma las variables creadas en .env (el archivo `.env` no debe subirse al repositorio).
Se agregó un archivo `.env.example` para referencia.

## Ejecucion

```bash
python main.py
```