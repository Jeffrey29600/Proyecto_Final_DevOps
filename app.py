from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Proyecto Final DevOps</title>

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 24px;
                font-family: Arial, Helvetica, sans-serif;
                background: linear-gradient(
                    135deg,
                    #090e20 0%,
                    #17234a 55%,
                    #30185c 100%
                );
                color: #ffffff;
            }

            .card {
                width: 100%;
                max-width: 720px;
                padding: 56px 36px;
                text-align: center;
                background: rgba(255, 255, 255, 0.07);
                border: 1px solid rgba(255, 255, 255, 0.16);
                border-radius: 24px;
                box-shadow: 0 24px 70px rgba(0, 0, 0, 0.3);
            }

            .badge {
                display: inline-block;
                padding: 10px 18px;
                margin-bottom: 24px;
                border-radius: 30px;
                background: rgba(65, 213, 157, 0.12);
                color: #71f0b2;
                font-size: 13px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            h1 {
                margin: 0 0 20px;
                font-size: clamp(36px, 7vw, 64px);
            }

            h2 {
                margin: 0 0 22px;
                font-size: clamp(23px, 4vw, 34px);
                color: #bea9ff;
            }

            p {
                color: #cbd5e1;
                font-size: 17px;
                line-height: 1.7;
            }

            .divider {
                height: 1px;
                margin: 30px 0;
                background: rgba(255, 255, 255, 0.15);
            }

            .technologies {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 12px;
                margin-top: 28px;
            }

            .technology {
                padding: 11px 16px;
                background: rgba(255, 255, 255, 0.1);
                border: 1px solid rgba(255, 255, 255, 0.12);
                border-radius: 12px;
                color: #ffffff;
                font-size: 14px;
            }

            .footer {
                margin-top: 34px;
                color: #94a3b8;
                font-size: 13px;
            }

            @media (max-width: 480px) {
                .card {
                    padding: 36px 20px;
                }
            }
        </style>
    </head>

    <body>
        <main class="card">
            <div class="badge">● PROYECTO EN PRODUCCIÓN</div>

            <h1>¡Hola Mundo! 🌎</h1>
            <h2>Proyecto Final DevOps</h2>

            <p>
                Aplicación web desarrollada con Python y Flask.
            </p>

            <p>
                Integración continua y despliegue automatizado
                mediante GitHub Actions y Docker.
            </p>

            <div class="divider"></div>

            <div class="technologies">
                <span class="technology">🐍 Python</span>
                <span class="technology">⚡ Flask</span>
                <span class="technology">🐳 Docker</span>
                <span class="technology">GitHub Actions</span>
                <span class="technology">☁️ Render</span>
            </div>

            <div class="footer">
                Proyecto Final DevOps | ITLA | 2026
            </div>
        </main>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
