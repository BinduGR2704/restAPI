from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DB_USER = "root"
DB_PASSWORD = "Bindugr04@"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "migrateFlask"

# URL encode @ as %40
DATABASE_URL_NO_DB = f"mysql+pymysql://{DB_USER}:Bindugr04%40@{DB_HOST}:{DB_PORT}"

engine = create_engine(DATABASE_URL_NO_DB, echo=True)

db_status = False

try:
    with engine.connect() as connection:
        connection.execute(text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"))
        print(f"{DB_NAME} database created successfully")
        db_status = True
except Exception as e:
    print("Operation failed: Could not initialize the database.", e)

if db_status:
    DATABASE_URL = f"mysql+pymysql://{DB_USER}:Bindugr04%40@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(DATABASE_URL, echo=True)
    SessionLocal = sessionmaker(bind=engine)
    print("Database ready to work")
else:
    print("Unable to create database due to an internal error.")
