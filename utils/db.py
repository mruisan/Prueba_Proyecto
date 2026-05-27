from pymongo import MongoClient, ASCENDING
from pymongo.errors import ConnectionFailure, CollectionInvalid


cliente_mongo = None
db = None


def inicializar_mongodb(app):
    """
    Inicializa la conexión con MongoDB usando la configuración de Flask.
    """
    global cliente_mongo, db

    mongo_uri = app.config["MONGO_URI"]
    mongo_db_name = app.config["MONGO_DB_NAME"]

    cliente_mongo = MongoClient(mongo_uri, serverSelectionTimeoutMS=3000)
    db = cliente_mongo[mongo_db_name]

    return db


def obtener_db():
    """
    Devuelve la base de datos activa.
    """
    if db is None:
        raise RuntimeError("La base de datos no ha sido inicializada.")
    return db


def comprobar_conexion():
    """
    Comprueba si MongoDB responde correctamente.
    """
    if cliente_mongo is None:
        return False, "MongoDB no ha sido inicializado."

    try:
        cliente_mongo.admin.command("ping")
        return True, "Conexión con MongoDB correcta."
    except ConnectionFailure:
        return False, "No se pudo conectar con MongoDB."
    except Exception as error:
        return False, f"Error al comprobar MongoDB: {error}"


def crear_colecciones_iniciales():
    """
    Crea las colecciones iniciales del proyecto si no existen.
    En este periodo crearemos la colección cursos.
    """
    base_datos = obtener_db()

    colecciones_existentes = base_datos.list_collection_names()

    if "cursos" not in colecciones_existentes:
        try:
            base_datos.create_collection("cursos")
        except CollectionInvalid:
            pass

    # Índice único para evitar códigos de curso duplicados.
    base_datos["cursos"].create_index(
        [("codigo", ASCENDING)],
        unique=True,
        name="idx_codigo_unico"
    )

    return True
