# Gestión de Cursos - Flask + MongoDB

Proyecto de ejemplo para abrir en Visual Studio Code.

Corresponde al **Periodo 7 - Conexión con MongoDB**.

## 1. Abrir el proyecto en Visual Studio Code

Abre la carpeta del proyecto:

```bash
code .
```

## 2. Crear entorno virtual

```bash
python -m venv venv
```

## 3. Activar entorno virtual

En Windows PowerShell:

```bash
venv\Scripts\activate
```

En CMD:

```bash
venv\Scripts\activate.bat
```

En Linux/macOS:

```bash
source venv/bin/activate
```

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## 5. Tener MongoDB funcionando

Opción A: MongoDB instalado en local.

La conexión usada por el proyecto es:

```text
mongodb://localhost:27017/
```

Opción B: MongoDB con Docker.

```bash
docker compose up -d
```

También puedes ejecutar en Windows:

```bash
iniciar_mongodb_docker.bat
```

## 6. Ejecutar la aplicación

```bash
python app.py
```

## 7. Abrir en el navegador

```text
http://127.0.0.1:5000/
```

## 8. Rutas disponibles

- `/`
- `/cursos`
- `/alumnos`
- `/usuarios`
- `/matriculas`
- `/acerca-de`
- `/comprobar-mongodb`
- `/crear-curso-prueba`
- `/listar-cursos-prueba`
- `/probar-flash`

## 9. Qué comprobar en clase

1. Pulsar **Comprobar MongoDB**.
2. Debe aparecer el mensaje: `Conexión con MongoDB correcta`.
3. Pulsar **Crear curso de prueba**.
4. Abrir MongoDB Compass.
5. Comprobar que existe:
   - Base de datos: `gestion_cursos`
   - Colección: `cursos`
6. Pulsar **Listar cursos de prueba** para ver los cursos desde Flask.

## 10. Problemas frecuentes

### Error: No module named pymongo

Solución:

```bash
pip install -r requirements.txt
```

### Error: No se pudo conectar con MongoDB

Soluciones:

- Comprueba que MongoDB está arrancado.
- Si usas Docker, ejecuta:

```bash
docker compose up -d
```

- Revisa que en `config.py` la URI sea:

```python
MONGO_URI = "mongodb://localhost:27017/"
```

### MongoDB Compass no muestra la base de datos

MongoDB no suele mostrar bases de datos vacías.

Pulsa primero en la aplicación:

```text
Crear curso de prueba
```

Después revisa Compass.
