
"""Generador de interacciones sociales de demostracion."""

import os
import pandas as pd


def crear_interacciones_prueba():

    if (
        os.path.exists("interactions.parquet")
        or os.path.exists("comments.parquet")
    ):
        print("Ya existen datos de interacciones.")
        print("No se modificaran los registros existentes.")
        return

    if not os.path.exists("users.parquet"):
        print("Primero debes crear los usuarios de prueba.")
        return

    if not os.path.exists("posts.parquet"):
        print("Primero debes crear las publicaciones de prueba.")
        return

    usuarios = pd.read_parquet("users.parquet")
    publicaciones = pd.read_parquet("posts.parquet")

    if not {1, 2, 3}.issubset(set(usuarios["user_id"])):
        print("Faltan usuarios de demostracion.")
        return

    if not {101, 102, 103, 104, 105, 106}.issubset(
        set(publicaciones["post_id"])
    ):
        print("Faltan publicaciones de demostracion.")
        return

    # Relaciones de seguimiento y likes.
    interacciones = [
        {"user_id": 2, "target_id": 1, "type": "follow"},
        {"user_id": 3, "target_id": 1, "type": "follow"},
        {"user_id": 1, "target_id": 2, "type": "follow"},
        {"user_id": 1, "target_id": 3, "type": "follow"},
        {"user_id": 3, "target_id": 2, "type": "follow"},

        {"user_id": 2, "target_id": 101, "type": "like"},
        {"user_id": 3, "target_id": 101, "type": "like"},
        {"user_id": 1, "target_id": 102, "type": "like"},
        {"user_id": 2, "target_id": 106, "type": "like"},
        {"user_id": 3, "target_id": 103, "type": "like"}
    ]

    # Comentarios de demostracion.
    comentarios = [
        {
            "comment_id": 1,
            "post_id": 101,
            "user_id": 2,
            "content": "Python es un excelente lenguaje.",
            "created_at": "2026-12-04 15:00:00"
        },
        {
            "comment_id": 2,
            "post_id": 103,
            "user_id": 3,
            "content": "Muy interesante el proyecto.",
            "created_at": "2026-12-04 15:30:00"
        },
        {
            "comment_id": 3,
            "post_id": 106,
            "user_id": 1,
            "content": "Las estructuras de datos son importantes.",
            "created_at": "2026-12-04 16:00:00"
        }
    ]

    pd.DataFrame(interacciones).to_parquet(
        "interactions.parquet", index=False
    )

    pd.DataFrame(comentarios).to_parquet(
        "comments.parquet", index=False
    )

    print("Interacciones de prueba creadas correctamente.")
    print("Comentarios de prueba creados correctamente.")


if __name__ == "__main__":
    crear_interacciones_prueba()
