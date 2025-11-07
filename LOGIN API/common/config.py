import psycopg2
import os
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", datefmt='%Y-%m-%d %H:%M:%S')

# Default database configurations
DB1 = {
    "host": "localhost",
    "database": "DB_NAME",
    "user": "USER_NAME",
    "password": "PASSWORD",
    "port": 5432
}

DB2 = {
    "host": "localhost",
    "database": "DB_NAME",
    "user": "USER_NAME",
    "password": "PASSWORD",
    "port": 5432
}

DB3 = {
    "host": "localhost",
    "database": "DB_NAME",
    "user": "USER_NAME",
    "password": "PASSWORD",
    "port": 5432
}

def get_connection(env="DEV"):
    """
    Establish a PostgreSQL database connection.
    Loads from environment variables if available,
    otherwise uses default DEV/PROD configuration.
    Returns a psycopg2 connection object or None on failure.
    """
    try:
        db_env = env.upper()

        # Try reading environment variables first, fallback to defaults
        if db_env == "DB1":
            defaults = DB1
        elif db_env == "DB2":
            defaults = DB2
        elif db_env == "DB2":
            defaults = DB3
        else:
            raise ValueError("Invalid database environment. Use 'DEV' or 'PROD'.")

        host = os.getenv(f"{db_env}_DB_HOST", defaults["host"])
        database = os.getenv(f"{db_env}_DB_NAME", defaults["database"])
        user = os.getenv(f"{db_env}_DB_USER", defaults["user"])
        password = os.getenv(f"{db_env}_DB_PASSWORD", defaults["password"])
        port = os.getenv(f"{db_env}_DB_PORT", defaults["port"])

        # Establish connection
        conn = psycopg2.connect(
            host=host,
            database=database,
            user=user,
            password=password,
            port=port
        )

        logging.info(f"Connected to {db_env} database: {database}")
        return conn

    except Exception as e:
        logging.error(f"Error occurred while connecting to {env} database: {e}")
        return None
