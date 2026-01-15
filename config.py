import os
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv('API_TOKEN')
API_BASE_URL = os.getenv('API_BASE_URL', 'https://iansaura.com/api') # (el default value evita tener que hacer la validacion)

if not API_TOKEN:
    raise ValueError("El API_TOKEN no esta configurado. Definilo en un .env .")


