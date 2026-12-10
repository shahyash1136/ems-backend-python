import os

from dotenv import load_dotenv

# Read the .env file so os.getenv can see its values
load_dotenv()

db_host = os.getenv("DATABASE_HOST")
db_name = os.getenv("DATABASE_NAME")
db_user = os.getenv("DATABASE_USER")
db_password = os.getenv("DATABASE_PASSWORD")
