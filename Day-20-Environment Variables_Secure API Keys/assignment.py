import os 
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
app_env = os.getenv('APP_ENV')

if not api_key:
    print("API key is missing")

if not app_env:
    print("App Environment is missing")

try:
    retries = os.getenv("MAX_RETRIES")
    retries = int(retries)
except (ValueError, TypeError):
    print("Max_retries is either missing or not available")
else:
    print("Now it is an integer")