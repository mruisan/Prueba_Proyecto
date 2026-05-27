from flask import Flask, render_template, flash, redirect, url_for
from config import Config
from utils.db import (
    inicializar_mongodb,
    comprobar_conexion,
    crear_colecciones_iniciales,
    obtener_db,
)


def crear_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializar MongoDB
    inicializar_mongodb(app)

    # Crear colecciones iniciales si MongoDB está disponible.
    # Si MongoDB no está arrancado, la aplicación Flask seguirá funcionando.
    try:
        crear_colecciones_iniciales()
        print("Colecciones iniciales comprobadas correctamente.")
    except Exception as error:
        print(f"AVISO: No se pudieron crear las colecciones iniciales: {error}")
        print("La aplicación arrancará igualmente, pero revisa que MongoDB esté funcionando.")

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/cursos")
    def cursos():
        return render_template(
            "pagina_simple.html",
            titulo="Cursos",
            descripcion="Módulo para gestionar los cursos de la aplicación."
        )

    @app.route("/alumnos")
    def alumnos():
        return render_template(
            "pagina_simple.html",
            titulo="Alumnos",
            descripcion="Módulo para gestionar los alumnos registrados."
        )

    @app.route("/usuarios")
    def usuarios():
        return render_template(
            "pagina_simple.html",
            titulo="Usuarios",
            descripcion="Módulo para gestionar usuarios y roles."
        )

    @app.route("/matriculas")
    def matriculas():
        return render_template(
            "pagina_simple.html",
            titulo="Matrículas",
            descripcion="Módulo para relacionar alumnos con cursos."
        )

    @app.route("/acerca-de")
    def acerca_de():
        return render_template(
            "pagina_simple.html",
            titulo="Acerca de",
            descripcion="Aplicación creada para la asignatura Desarrollo de Aplicaciones Web."
        )

    @app.route("/probar-flash")
    def probar_flash():
        flash("Este es un mensaje de prueba generado con flash.", "success")
        return redirect(url_for("index"))

    @app.route("/comprobar-mongodb")
    def comprobar_mongodb():
        conexion_correcta, mensaje = comprobar_conexion()

        if conexion_correcta:
            flash(mensaje, "success")
        else:
            flash(mensaje, "danger")

        return redirect(url_for("index"))

    @app.route("/crear-curso-prueba")
    def crear_curso_prueba():
        conexion_correcta, mensaje = comprobar_conexion()

        if not conexion_correcta:
            flash(mensaje, "danger")
            return redirect(url_for("index"))

        base_datos = obtener_db()

        curso = {
            "nombre": "Desarrollo de Aplicaciones Web",
            "codigo": "DAW-01",
            "tipo": "Especialidad Complementaria",
            "departamento": "TCI",
            "fecha_inicio": "2026-02-01",
            "fecha_fin": "2026-03-15"
        }

        existe = base_datos["cursos"].find_one({"codigo": curso["codigo"]})

        if existe:
            flash("El curso de prueba ya existe en MongoDB.", "warning")
        else:
            base_datos["cursos"].insert_one(curso)
            flash("Curso de prueba insertado correctamente en MongoDB.", "success")

        return redirect(url_for("index"))

    @app.route("/listar-cursos-prueba")
    def listar_cursos_prueba():
        conexion_correcta, mensaje = comprobar_conexion()

        if not conexion_correcta:
            flash(mensaje, "danger")
            return redirect(url_for("index"))

        base_datos = obtener_db()
        cursos = list(base_datos["cursos"].find())

        for curso in cursos:
            curso["_id"] = str(curso["_id"])

        return render_template("cursos/listado_prueba.html", cursos=cursos)

    @app.route("/flash-success")
    def flash_success():
        flash("Operación realizada correctamente.", "success")
        return redirect(url_for("index"))

    @app.route("/flash-error")
    def flash_error():
        flash("Se ha producido un error.", "danger")
        return redirect(url_for("index"))

    @app.route("/flash-warning")
    def flash_warning():
        flash("Revisa los datos introducidos.", "warning")
        return redirect(url_for("index"))

    @app.errorhandler(404)
    def pagina_no_encontrada(error):
        return render_template(
            "pagina_simple.html",
            titulo="Página no encontrada",
            descripcion="La página solicitada no existe."
        ), 404

    return app


app = crear_app()


if __name__ == "__main__":
    app.run(debug=True)
