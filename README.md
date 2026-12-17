# API de usuarios y juegos con Django

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 3 Módulo 2 |
| Versión | 0.0.2 |
| Fecha de inicio | 15 de diciembre de 2026 |
| Última actualización | 17 de diciembre de 2026 |
| Estado | API de usuarios funcional |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git |

API REST desarrollada con **Django 4.2** y **Django REST Framework**. Proporciona un CRUD completo para usuarios (GET, POST, PUT, DELETE) conectado a MySQL. Incluye rutas de práctica sobre peticiones HTTP y define los modelos de juegos y géneros.

## 2. Tecnologías

| Tecnología | Utilización |
|---|---|
| Python 3.9 | Lenguaje del backend |
| Django 4.2 | Framework web: rutas, modelos y migraciones |
| Django REST Framework | Vistas y serializers de la API |
| MySQL (Docker) | Base de datos de Django y de las consultas SQL de práctica |
| PyMySQL | Conector entre Django y MySQL |
| python-dotenv | Carga de variables desde `.env` |

Herramientas: VS Code, Git y GitHub, Postman, DBeaver.

## 3. Estructura del proyecto

```text
Modulo2MasterTarea3/
├── api_server/          # Configuración del proyecto (settings y rutas principales)
├── api_view/            # Rutas de práctica: parámetros, body y métodos HTTP. Se usa para testear cosas, OJO hay que quitarla.
├── users/               # Modelo, serializer y vistas de usuarios
├── games/               # Modelos Game y GameGenre
├── test/queries.sql     # Consultas SQL para MySQL
├── hello_worlds.py      # Cliente de prueba con requests Se usa para testear cosas, OJO hay que quitarla.
├── docker-compose.yml   # Contenedor de MySQL
├── requieremets.txt     # Dependencias
├── .env.example         # Plantilla de variables de entorno
└── manage.py
```

## 4. Instalación

Requisitos: Python 3.9, Git y, para MySQL, Docker.

```bash
git clone https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git
cd Modulo2MasterTarea3

python3 -m venv venv
source venv/bin/activate

pip install -r requieremets.txt
```

### 4.1. Variables de entorno

```bash
cp .env.example .env
```

Completa los valores en `.env`. Este archivo no se sube a git.

| Variable | Descripción |
|---|---|
<!-- | `DJANGO_SECRET_KEY` | Clave secreta de Django. Obligatoria |
| `DJANGO_DEBUG` | `True` solo en desarrollo | -->
| `MYSQL_ROOT_PASSWORD` | Contraseña de root de MySQL |
| `MYSQL_DATABASE` | Nombre de la base de datos |
| `MYSQL_USER` | Usuario de MySQL (distinto de `root`) |
| `MYSQL_PASSWORD` | Contraseña de ese usuario |

<!-- Para generar la clave de Django:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
``` -->

### 4.2. Base de datos y servidor

Django se conecta a MySQL en `127.0.0.1:3306`, así que el contenedor debe estar en marcha.

```bash
docker compose up -d
python manage.py migrate
python manage.py runserver
```

El servidor queda en `http://localhost:8000/`. Se detiene con `Control + C`.

Después de cambiar un modelo:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4.3. Conexión de Django con MySQL

La conexión usa estos archivos:

- `requieremets.txt`: `PyMySQL[rsa]`. El extra `rsa` es necesario para la autenticación de MySQL reciente.
- `api_server/__init__.py`: registra PyMySQL como conector.

```python
import pymysql

pymysql.install_as_MySQLdb()
```

- `api_server/settings.py`: lee los datos de acceso desde `.env`.

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ['MYSQL_DATABASE'],
        'USER': os.environ['MYSQL_USER'],
        'PASSWORD': os.environ['MYSQL_PASSWORD'],
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {'charset': 'utf8mb4'},
    }
}
```

A tener en cuenta:

- Django lee la tabla `users` de MySQL, definida en `test/queries.sql`, con `managed = False`.
- Los datos guardados antes en `db.sqlite3` no se copian a MySQL.
- Si aparece `Access denied`, revisa `.env`: MySQL crea el usuario y la contraseña solo la primera vez que arranca.

## 5. Endpoints

### 5.1. Usuarios

Todas las rutas devuelven mensajes personalizados. **Recuerda: usa barra final en la URL** (`/users/1/`, no `/users/1`).

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/users/` | Lista todos los usuarios | 200 |
| POST | `/users/` | Crea un usuario | 201 (éxito), 400 (error) |
| GET | `/users/{id}/` | Obtiene un usuario por ID | 200 (éxito), 404 (no existe) |
| PUT | `/users/{id}/` | Actualiza un usuario | 200 (éxito), 400 (error), 404 (no existe) |
| DELETE | `/users/{id}/` | Elimina un usuario | 200 (éxito), 404 (no existe) |

**Campos del modelo:**
- `id`: identificador (solo lectura)
- `name`: nombre completo (obligatorio)
- `username`: nombre de usuario (obligatorio)
- `email`: correo electrónico (obligatorio, único)

**Ejemplo de body para POST y PUT:**

```json
{
    "name": "Marc García",
    "username": "MarcG",
    "email": "marc@example.com"
}
```

**Respuestas:**

GET `/users/` (lista):
```json
[
    {
        "id": 1,
        "name": "Abel",
        "username": "photocuba",
        "email": "photocuba@gmail.com"
    },
    ...
]
```

POST `/users/` (creación exitosa):
```json
{
    "message": "Usuario creado correctamente",
    "user": {
        "id": 6,
        "name": "Marc García",
        "username": "MarcG",
        "email": "marc@example.com"
    }
}
```

GET `/users/1/` (detalle):
```json
{
    "message": "Usuario encontrado",
    "user": {
        "id": 1,
        "name": "Abel",
        "username": "photocuba",
        "email": "photocuba@gmail.com"
    }
}
```

PUT `/users/1/` (actualización exitosa):
```json
{
    "message": "Usuario actualizado correctamente",
    "user": {
        "id": 1,
        "name": "Abel Updated",
        "username": "photocuba",
        "email": "photocuba@gmail.com"
    }
}
```

DELETE `/users/1/` (eliminación exitosa):
```json
{
    "message": "Usuario \"Abel\" eliminado correctamente"
}
```

### 5.2. Rutas de práctica

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api-view/` | Mensaje de saludo |
| GET | `/api-view/echo/` | Devuelve el body JSON recibido |
| GET | `/api-view/query-params/?name=Ana` | Saluda usando un parámetro de consulta |
| GET | `/api-view/path-params/Ana/` | Saluda usando un parámetro de la ruta |
| POST | `/api-view/post-echo/` | Devuelve el JSON enviado, con estado 201 |
| DELETE | `/api-view/delete/` | Simula un borrado |

Con el servidor en marcha, `python hello_worlds.py` prueba las dos primeras.

## 6. Modelo de datos

### 6.1. Base de datos MySQL

Esquema definido en [test/queries.sql](test/queries.sql).

```mermaid
erDiagram
    users ||--o{ users_games : tiene
    games ||--o{ users_games : aparece_en
    users ||--o{ users_channels : sigue
    channels ||--o{ users_channels : aparece_en
    games {
        int id PK
        varchar name
        varchar genre
    }
    users {
        int id PK
        varchar name
        varchar username
        varchar email UK
    }
    channels {
        int id PK
        varchar name
    }
    users_games {
        int user_id PK, FK
        int game_id PK, FK
    }
    users_channels {
        int user_id PK, FK
        int channel_id PK, FK
    }
```

| Relación | Tipo | Tabla intermedia |
|---|---|---|
| Usuarios y juegos | Muchos a muchos | `users_games` |
| Usuarios y canales | Muchos a muchos | `users_channels` |

Al borrar un usuario, un juego o un canal, sus relaciones se borran en cascada (`ON DELETE CASCADE`).

### 6.2. Modelos de Django

```mermaid
erDiagram
    USER {
        int id PK
        string username
        string email UK
        int age
        date created_at
        date updated_at
    }
    GAMEGENRE ||--o{ GAME : tiene
    GAMEGENRE {
        int id PK
        string name
        date created_at
        date updated_at
    }
    GAME {
        int id PK
        string name
        int genre_id FK
        date created_at
        date updated_at
    }
```

## 7. Consultas SQL en MySQL

[test/queries.sql](test/queries.sql) crea y llena las tablas `games`, `users`, `channels`, `users_games` y `users_channels`. Son independientes de los modelos de Django, que usan sus propias tablas en la misma base de datos.

```bash
docker compose up -d      # iniciar
docker ps                 # comprobar
docker compose down       # detener
```

Conexión desde DBeaver: host `localhost`, puerto `3306`, con la base de datos, el usuario y la contraseña de `.env`.

Ejecuta los bloques en orden y una sola vez: las tablas de relación necesitan que existan las demás, y repetir las inserciones de datos da `Duplicate entry`.

## 8. Cambios recientes

- ✅ **API de usuarios completamente funcional:** GET, POST, PUT y DELETE con mensajes personalizados.
- ✅ **Conexión a MySQL:** Django lee la tabla `users` que definen las consultas SQL.
- ✅ **Validaciones:** `email` debe ser único; `name`, `username` y `email` son obligatorios.

## 9. Pendientes

- **Juegos:** `games` tiene modelos, pero aún no tiene vistas, serializers ni rutas.
- **Canales:** `channels` está definido en `test/queries.sql`, pero no tiene endpoints.
- **Relaciones:** las tablas `users_games` y `users_channels` existen pero no se pueden manipular desde la API.
- **Pruebas:** no hay pruebas automatizadas.
- **Autenticación:** no incluida.

## 9. Referencias

- [Django 4.2](https://docs.djangoproject.com/en/4.2/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Docker Compose](https://docs.docker.com/compose/)
- [python-dotenv](https://saurabh-kumar.com/python-dotenv/)

## 10. Declaración de uso de herramientas de IA

Este proyecto se desarrolló con apoyo de un asistente de IA (Claude, de Anthropic), utilizado desde Claude Code en VS Code.

**Para qué se utilizó:** explicar errores, proponer código, preparar las consultas SQL, configurar las variables de entorno y redactar esta documentación.

**Límites de la verificación:** los endpoints se comprobaron con el cliente de pruebas de Django y una base de datos en memoria, no con una suite automatizada. El asistente no ejecutó las consultas SQL en MySQL.

**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.
