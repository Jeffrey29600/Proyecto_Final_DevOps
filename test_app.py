from app import app


def test_pagina_principal():
    cliente = app.test_client()
    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert "Hola Mundo" in respuesta.get_data(as_text=True)
    assert "Proyecto Final DevOps" in respuesta.get_data(as_text=True)
