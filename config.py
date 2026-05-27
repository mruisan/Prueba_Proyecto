import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "clave-secreta-desarrollo"
    DEBUG = True

    # MongoDB local.
    # Si MongoDB está instalado en el equipo o levantado con Docker, esta URI funcionará.
    MONGO_URI = os.environ.get("MONGO_URI") or "mongodb://localhost:27017/"
    MONGO_DB_NAME = os.environ.get("MONGO_DB_NAME") or "gestion_cursos"
