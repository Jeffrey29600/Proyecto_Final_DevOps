from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Proyecto Final DevOps</title>
    </head>
    <body style="font-family: Arial; text-align: center; margin-top: 100px;">
        <h1>¡Hola Mundo! 🌎</h1>
        <h2>Proyecto Final DevOps</h2>
        <p>Aplicación web desarrollada con Python y Flask.</p>
        <p>Integración continua y despliegue con GitHub Actions y Docker.</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
