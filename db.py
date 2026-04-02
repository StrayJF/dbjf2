from sqlmodel import create_engine, SQLModel, Session

# REEMPLAZA SOLO LA CONTRASEÑA
USUARIO = "postgres"
PASSWORD = "postgres" 
ENDPOINT = "database.curk8egg62pe.us-east-1.rds.amazonaws.com"
NOMBRE_DB = "postgres"

DATABASE_URL = f"postgresql://{USUARIO}:{PASSWORD}@{ENDPOINT}:5432/{NOMBRE_DB}"

engine = create_engine(DATABASE_URL)

def crear_tablas():
    SQLModel.metadata.create_all(engine)

def obtener_sesion():
    with Session(engine) as session:
        yield session