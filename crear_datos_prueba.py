
"""Generador de usuarios ficticios para MiniSocial."""

import os
import secrets
import pandas as pd

from registro_usuarios import generar_hash


def crear_datos_prueba():
    """Crear usuarios de demostracion."""

    if os.path.exists("users.parquet"):
        print("Ya existen usuarios. No se modificaran.")
        return

    contrasena = "Demo1234"

    usuarios = [
        {
            "user_id": 1,
            "name": "Carlos",
            "email": "carlos@example.com",
            "bio": "Estudiante de programacion.",
            "created_at": "2026-12-01"
        },
        {
            "user_id": 2,
            "name": "Maria",
            "email": "maria@example.com",
            "bio": "Me gusta la tecnologia.",
            "created_at": "2026-12-02"
        },
        {
            "user_id": 3,
            "name": "Pedro",
            "email": "pedro@example.com",
            "bio": "Aprendiendo Python.",
            "created_at": "2026-12-03"
        }
    ]

    for usuario in usuarios:
        salt = secrets.token_hex(16)
        usuario["salt"] = salt
        usuario["password_hash"] = generar_hash(contrasena, salt)

    columnas = [
        "user_id",
        "name",
        "email",
        "password_hash",
        "salt",
        "bio",
        "created_at"
    ]

    df = pd.DataFrame(usuarios, columns=columnas)
    df.to_parquet("users.parquet", index=False)

    print("Usuarios de prueba creados correctamente.")
    print("Contrasena de demostracion: Demo1234")


if __name__ == "__main__":
    crear_datos_prueba()
