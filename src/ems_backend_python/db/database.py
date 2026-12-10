import time

import psycopg2
from psycopg2.extras import RealDictCursor

from ems_backend_python.core.config import db_host, db_name, db_password, db_user

# Keep trying until the database accepts the connection
while True:
    try:
        conn = psycopg2.connect(
            host=db_host,
            database=db_name,
            user=db_user,
            password=db_password,
            cursor_factory=RealDictCursor,  # rows come back as dicts
        )
        cursor = conn.cursor()
        print("Database connection was successful")
        break
    except psycopg2.Error as error:
        print("Connecting to database failed")
        print("Error:", error)
        time.sleep(2)
