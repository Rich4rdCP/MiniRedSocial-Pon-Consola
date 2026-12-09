"""Generador de publicaciones de demostracion."""

import os
import pandas as pd

if os.path.exists("posts.parquet"):
    print("Ya existen publicaciones. No se modificaran.")
    raise SystemExit

if not os.path.exists("users.parquet"):
    print("Primero debes crear los usuarios de prueba.")
    raise SystemExit

usuarios = pd.read_parquet("users.parquet")

if not {1, 2, 3}.issubset(set(usuarios["user_id"])):
    print("Faltan usuarios de demostracion.")
    raise SystemExit

# Publicaciones de nuestros usuarios
publicaciones = [
    {
        "post_id": 101,
        "user_id": 1,
        "content": "Hoy estoy aprendiendo Python.",
        "created_at": "2026-12-01 09:30:00"
    },
    {
        "post_id": 102,
        "user_id": 2,
        "content": "Me encanta la programación.",
        "created_at": "2026-12-02 10:00:00"
    },
    {
        "post_id": 103,
        "user_id": 1,
        "content": "Estoy desarrollando una red social.",
        "created_at": "2026-12-03 11:00:00"
    },
    {
        "post_id": 104,
        "user_id": 1,
        "content": "Mi primera publicación en la plataforma.",
        "created_at": "2026-12-02 08:00:00"
    },
    {
        "post_id": 105,
        "user_id": 2,
        "content": "Aprendiendo nuevas tecnologías.",
        "created_at": "2026-12-03 12:00:00"
    },
    {
    "post_id": 106,
    "user_id": 3,
    "content": "Practicando estructuras de datos.",
    "created_at": "2026-12-04 14:00:00"
    }
]


# Convertir los datos en una tabla
df = pd.DataFrame(publicaciones)

# Guardar en formato Parquet
df.to_parquet("posts.parquet", index=False)

print("Publicaciones de prueba creadas correctamente.")