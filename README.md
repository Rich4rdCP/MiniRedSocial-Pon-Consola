
# MiniSocial | Red Social por Consola

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Apache Parquet](https://img.shields.io/badge/Apache-Parquet-blue)
![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-36%20Passed-brightgreen)

## Descripción

MiniSocial es una aplicación de red social desarrollada en Python que funciona completamente mediante una interfaz por consola.

Permite registrar usuarios, iniciar sesión, administrar perfiles, crear publicaciones, realizar interacciones sociales y buscar contenido dentro de la plataforma.

El proyecto fue desarrollado en equipo como parte de la asignatura Fundamentos de Programación del Instituto Tecnológico de las Américas (ITLA).

Su objetivo es aplicar conceptos de programación, estructuras de datos, algoritmos, autenticación y almacenamiento persistente mediante una aplicación funcional.

## Mi contribución al proyecto

**Richard Cabrera Pennard — [Rich4rdCP](https://github.com/Rich4rdCP)**

Durante el desarrollo del proyecto fui responsable del sistema de publicaciones, feed y búsqueda de contenido.

Mis principales aportaciones fueron:

- Implementación del sistema CRUD de publicaciones.
- Creación, visualización, edición y eliminación de publicaciones.
- Generación automática de identificadores.
- Validación de permisos de edición y eliminación.
- Implementación del feed general de publicaciones.
- Ordenamiento cronológico de contenido.
- Búsqueda mediante palabras clave.
- Filtrado de publicaciones por usuario.
- Integración del módulo de interacciones con el menú principal.
- Documentación y preparación de datos de demostración.
- Preparación de una versión independiente para mi portafolio.

## Funcionalidades

### Registro y autenticación

- Registro de nuevos usuarios.
- Validación de correos electrónicos duplicados.
- Protección de contraseñas mediante PBKDF2-HMAC-SHA256 y salt.
- Inicio y cierre de sesión.

### Gestión de perfiles

- Visualización de información personal.
- Edición del nombre y descripción.
- Consulta de publicaciones propias.
- Estadísticas de publicaciones y seguidores.

### Sistema de publicaciones

- Creación de publicaciones de texto.
- Visualización de publicaciones propias.
- Edición y eliminación de contenido.
- Identificadores numéricos.
- Registro automático de fecha y hora.
- Validación de propiedad de las publicaciones.
- Eliminación de interacciones asociadas a publicaciones eliminadas.

### Interacciones sociales

- Dar y quitar likes.
- Comentar publicaciones.
- Visualizar comentarios.
- Seguir y dejar de seguir usuarios.
- Consultar seguidores y usuarios seguidos.
- Validación de interacciones duplicadas.

### Feed y búsqueda

- Visualización de publicaciones de todos los usuarios.
- Ordenamiento desde las publicaciones más recientes.
- Filtrado por nombre de usuario.
- Búsqueda mediante palabras clave.
- Búsquedas sin distinción entre mayúsculas y minúsculas.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje principal |
| Pandas | Manipulación y procesamiento de datos |
| PyArrow | Lectura y escritura de archivos Parquet |
| Apache Parquet | Almacenamiento persistente |
| Hashlib | Hashing de contraseñas |
| Secrets | Generación de salt |
| Datetime | Registro de fechas y horas |
| Git | Control de versiones |
| GitHub | Colaboración y alojamiento del código |

## Arquitectura del proyecto

El proyecto utiliza una estructura modular que permite separar las responsabilidades de cada componente.

    MiniSocial/
    ├── main.py
    ├── registro_usuarios.py
    ├── perfiles.py
    ├── publicaciones.py
    ├── interacciones.py
    ├── feed.py
    ├── crear_datos_prueba.py
    ├── crear_publicaciones_prueba.py
    ├── crear_interacciones_prueba.py
    ├── probar_interacciones.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

| Módulo | Responsabilidad |
|---|---|
| main.py | Menús e integración de los módulos |
| registro_usuarios.py | Registro y autenticación |
| perfiles.py | Gestión de perfiles |
| publicaciones.py | Operaciones CRUD de publicaciones |
| interacciones.py | Likes, comentarios y seguidores |
| feed.py | Visualización y búsqueda de contenido |
| crear_datos_prueba.py | Generación de usuarios ficticios |
| crear_publicaciones_prueba.py | Generación de publicaciones de demostración |
| crear_interacciones_prueba.py | Generación de interacciones de demostración |
| probar_interacciones.py | Pruebas automatizadas |
| requirements.txt | Dependencias necesarias |

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Rich4rdCP/MiniRedSocial-Pon-Consola.git
```

### 2. Entrar en la carpeta

```bash
cd MiniRedSocial-Pon-Consola
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python main.py
```

El usuario puede crear una cuenta nueva o utilizar los datos de demostración.

## Datos de demostración

El proyecto incluye scripts que permiten generar información ficticia para probar las funcionalidades sin utilizar datos personales reales.

Se recomienda ejecutarlos en una instalación nueva del proyecto y en el siguiente orden:

```bash
python crear_datos_prueba.py
python crear_publicaciones_prueba.py
python crear_interacciones_prueba.py
```

Posteriormente, ejecutar:

```bash
python main.py
```

### Cuenta de demostración

| Campo | Valor |
|---|---|
| Correo | carlos@example.com |
| Contraseña | Demo1234 |

Estas credenciales son exclusivamente para fines de demostración.

## Almacenamiento de información

MiniSocial utiliza archivos Apache Parquet para conservar la información entre diferentes ejecuciones del programa.

| Archivo | Información almacenada |
|---|---|
| users.parquet | Usuarios y perfiles |
| posts.parquet | Publicaciones |
| comments.parquet | Comentarios |
| interactions.parquet | Likes y seguidores |

Los archivos se generan localmente y están excluidos del control de versiones mediante `.gitignore`.

Esto permite distribuir el código fuente sin incluir los datos personales generados durante el uso de la aplicación.

## Seguridad y validaciones

- Las contraseñas se almacenan mediante hashing, no como texto plano.
- Se utiliza PBKDF2-HMAC-SHA256 con 600,000 iteraciones.
- Se genera un salt para cada usuario.
- Se validan los permisos sobre las publicaciones.
- Se rechazan interacciones duplicadas.
- Se comprueba la existencia de usuarios y publicaciones.
- Los archivos de datos locales se excluyen del repositorio.
- Los generadores de demostración incluyen protecciones contra sobrescrituras.

## Pruebas automatizadas

El módulo de interacciones sociales cuenta con 36 pruebas automatizadas ejecutadas satisfactoriamente.

| Resultado | Cantidad |
|---|---:|
| Pruebas ejecutadas | 36 |
| Pruebas aprobadas | 36 |
| Pruebas fallidas | 0 |

Las pruebas incluyen validaciones de likes, comentarios, seguidores, persistencia de datos, identificadores y eliminación de interacciones.

Para ejecutarlas:

```bash
python probar_interacciones.py
```

Las pruebas utilizan una carpeta temporal con datos ficticios para evitar modificar los registros locales de la aplicación.

## Conceptos de programación aplicados

- Programación orientada a objetos.
- Clases y objetos.
- Programación modular.
- Funciones y parámetros.
- Listas y diccionarios.
- Estructuras condicionales.
- Ciclos e iteraciones.
- Operaciones CRUD.
- Algoritmos de búsqueda.
- Algoritmos de ordenamiento.
- Funciones lambda.
- Validación de datos.
- Persistencia de información.
- Hashing de contraseñas.
- Pruebas automatizadas.
- Control de versiones.

## Posibles mejoras futuras

- Implementación de una interfaz gráfica.
- Migración a una base de datos relacional.
- Optimización de los algoritmos de búsqueda.
- Incorporación de mensajes privados.
- Sistema de notificaciones.
- Publicaciones con imágenes.
- Desarrollo de una API REST.
- Ampliación de las pruebas automatizadas.

## Estado del proyecto

Proyecto académico funcional con sus módulos principales integrados y pruebas de interacciones completadas satisfactoriamente.

Esta versión fue preparada como parte de mi portafolio personal de desarrollo de software.

## Equipo de desarrollo

- Jhansel Ureña.
- Prandy Pérez.
- Miguel Soto.
- Richard Cabrera Pennard.

### Información académica

- Institución: Instituto Tecnológico de las Américas (ITLA).
- Asignatura: Fundamentos de Programación.
- Profesor: Carlos B. Ogando M.
- Año: 2026.

## Repositorio original

El proyecto fue desarrollado de manera colaborativa.

[Consultar repositorio original del equipo](https://github.com/jhanseljazael0224-bit/MiniRedSocial-Proyecto-Final-)

## Contacto

**Richard Cabrera Pennard**

Estudiante de tecnología y desarrollo de software.

GitHub: [Rich4rdCP](https://github.com/Rich4rdCP)
