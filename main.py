import requests
from requests.exceptions import RequestException, Timeout, HTTPError
import logging
from config import API_TOKEN, API_BASE_URL
import os
import time
import pandas as pd



logging.basicConfig(
    level= logging.INFO,
    format= '%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Funcion que obtiene datos de la API (con reintentos automaticos)
def fetch_data(dataset_type: str = 'ecommerce', rows: int = 1000, max_retries: int = 3) -> dict:
    
    url = f'{API_BASE_URL}/datasets.php'
    params = {
        'type': dataset_type,
        'rows': rows,
        'token': API_TOKEN
    }

    for attempt in range(max_retries):
        try:
            logger.info(f'Fetching data (attempt: {attempt +1}/{max_retries})')
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status() # Para excepcion si sale un error HTTP (4xx o 5xx).
            return response.json()
        except (Timeout, RequestException) as e:
            logger.warning(f'Request failed: {e}')
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise


# Funcion para transformar datos
def transform_data (data: dict) -> pd.DataFrame:
    orders = data.get('tables', {}).get('orders', [])
    df = pd.DataFrame(orders)

    if df.empty:
        logger.warning('No data to process')
        return df
    
    # transformacion
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['total'] = pd.to_numeric(df['total'], errors= 'coerce')

    df['order_month'] = df['order_date'].dt.to_period('M').astype(str)
    df['is_high_value'] = df['total'] > 100
    df['order_year'] = df['order_date'].dt.year
    df['week_day'] = df['order_date'].dt.day_name()

    #validacion
    total_invalid = df['total'].isna().sum()
    if total_invalid > 0:
        logger.warning(f'There are {total_invalid} orders with an invalid "total"')

    logger.info(f'Ordenes transformadas: {len(df)}.')
    return df

# Funcion para guardar datos particionados
def save_data(df: pd.DataFrame, output_dir: str = 'output') -> None:
    
    os.makedirs(output_dir, exist_ok=True)
    
    df.to_parquet(f'{output_dir}/orders', partition_cols=['order_year','order_month'], index=False) # Particion por mes.   
    df.to_parquet(f'{output_dir}/orders_all.parquet', index=False) # Archivo consolidado

    logger.info(f'{len(df)} saved records.')


# Pipeline completo
def main():
    logger.info('-_-' * 30)
    logger.info("API Pipeline: starting")
    logger.info('-_-' * 30)

    try:
        # (E)xtraccion
        data_raw = fetch_data(rows=5000)

        # Transformacion
        df = transform_data(data_raw)
        if df.empty:
            logger.error("No data to save.")
            return
        
        # Carga / (L)oad
        save_data(df)

        logger.info('*' * 30)
        logger.info('Success! Pipeline completed.')
        logger.info('*' * 30)
    
    except Exception as e:
        logger.error(f'Pipeline failed: {e}')
        raise


if __name__ == '__main__':
    main()

