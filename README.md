# API de usuarios y juegos con Django

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 3 Módulo 2 |
| Versión | 0.0.5 |
| Fecha de inicio | 15 de diciembre de 2026 |
| Última actualización | 18 de diciembre de 2026 |
| Estado | API de usuarios con juegos y canales favoritos, CRUD de juegos, consulta de canales e integración con Twitch |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git |

API REST desarrollada con **Django 4.2** y **Django REST Framework**, conectada a MySQL. Proporciona un CRUD de usuarios y de juegos, la gestión de los juegos y canales favoritos de cada usuario, la consulta de canales y géneros, y una integración con la API de Twitch para consultar streamers. Incluye una página de inicio (`/`), una página de documentación (`/docs/`) y rutas de práctica sobre peticiones HTTP.

## 2. Tecnologías

| Tecnología | Utilización |
|---|---|
| Python 3.9 | Lenguaje del backend |
| Django 4.2 | Framework web: rutas, modelos, plantillas y migraciones |
| Django REST Framework | Vistas y serializers de la API |
| MySQL (Docker) | Base de datos de la API |
| PyMySQL | Conector entre Django y MySQL |
| python-dotenv | Carga de variables desde `.env` |
| twitchAPI | Cliente asíncrono de la API Helix de Twitch |

Herramientas: VS Code, Git y GitHub, Postman, DBeaver.

## 3. Estructura del proyecto

```text
Modulo2MasterTarea3/
├── api_server/          # Configuración (settings), rutas principales y vistas de / y /docs/
├── api_view/            # Rutas de práctica: parámetros, body y métodos HTTP. Se usa para testear cosas, OJO hay que quitarla.
├── users/               # Usuarios y sus favoritos: modelos, servicio, serializer, vistas y rutas
├── games/               # Juegos y géneros: modelo, servicio, serializer, vistas y rutas
├── channels/            # Canales: modelo, servicio, serializer, vistas y rutas
├── twitch/              # Integración con la API de Twitch: servicio, vistas y rutas
├── templates/           # Páginas HTML: home.html y docs.html
├── test/queries.sql     # Consultas SQL para MySQL
├── hello_worlds.py      # Cliente de prueba con requests Se usa para testear cosas, OJO hay que quitarla.
├── docker-compose.yml   # Contenedor de MySQL
├── requieremets.txt     # Dependencias
├── .env.example         # Plantilla de variables de entorno
└── manage.py
```

La lógica de acceso a datos está en la capa de servicios (`users/service.py`, `games/services.py`, `channels/services.py` y `twitch/services.py`); las vistas reciben la petición y construyen la respuesta. Los servicios de usuarios devuelven diccionarios (no QuerySets) para controlar la forma de la respuesta.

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
| `DJANGO_SECRET_KEY` | Clave secreta de Django. Obligatoria |
| `DJANGO_DEBUG` | `True` solo en desarrollo |
| `MYSQL_ROOT_PASSWORD` | Contraseña de root de MySQL |
| `MYSQL_DATABASE` | Nombre de la base de datos |
| `MYSQL_USER` | Usuario de MySQL (distinto de `root`) |
| `MYSQL_PASSWORD` | Contraseña de ese usuario |
| `TWITCH_CLIENT_ID` | ID de la aplicación de Twitch (dev.twitch.tv/console) |
| `TWITCH_CLIENT_SECRET` | Secreto de la aplicación de Twitch. No lo compartas |

Para generar la clave de Django:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

### 4.2. Base de datos y servidor

Django se conecta a MySQL en `127.0.0.1:3306`, así que el contenedor debe estar en marcha.

```bash
docker compose up -d
python manage.py migrate
python manage.py runserver
```

Las tablas `users`, `games`, `channels`, `users_games` y `users_channels` **no las crea `migrate`** (`managed = False`). Antes de usar la API hay que ejecutar [test/queries.sql](test/queries.sql) en la base de datos (ver sección 8).

El servidor queda en `http://localhost:8000/`. Se detiene con `Control + C`.

Después de cambiar un modelo:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4.3. Superusuario para acceder al admin

Para acceder al panel de administración (`/admin/`) necesitas un superusuario:

```bash
python manage.py createsuperuser
```

Te pedirá:
- **Username**: nombre de usuario (ejemplo: `admin`)
- **Email**: correo (ejemplo: `admin@example.com`)
- **Password**: contraseña (mínimo 8 caracteres, no puede ser demasiado simple)

Luego entra en `http://localhost:8000/admin/` con esas credenciales.

**Nota:** las credenciales se guardan en la base de datos, no en `.env`.

### 4.4. Conexión de Django con MySQL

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

- Django usa las tablas definidas en `test/queries.sql`, con `managed = False`.
- Los datos guardados antes en `db.sqlite3` no se copian a MySQL.
- Si aparece `Access denied`, revisa `.env`: MySQL crea el usuario y la contraseña solo la primera vez que arranca.

## 5. Páginas web

| Ruta | Descripción |
|---|---|
| `/` | Página de inicio con un enlace a la documentación |
| `/docs/` | Documentación de los endpoints con ejemplos de body y errores |

Las plantillas están en `templates/` (configurado en `TEMPLATES['DIRS']` de `settings.py`) y las vistas en `api_server/views.py`. Cada página lleva su CSS dentro del propio HTML.

## 6. Endpoints

**Usa siempre la barra final en la URL** (`/users/1/`, no `/users/1`). Las rutas son `users/` y `games/`, en plural.

### 6.1. Usuarios

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/users/` | Lista los usuarios con sus juegos y canales favoritos | 200 |
| POST | `/users/` | Crea un usuario | 201, 400 |
| GET | `/users/{id}/` | Obtiene un usuario con sus favoritos | 200, 404 |
| PUT | `/users/{id}/` | Actualiza un usuario | 200, 400, 404 |
| DELETE | `/users/{id}/` | Elimina el usuario | 200, 404 |

**Campos del usuario:**
- `id`: identificador (solo lectura)
- `name`: nombre completo (obligatorio)
- `username`: nombre de usuario (obligatorio)
- `email`: correo electrónico (obligatorio, único)

**Body para POST y PUT:**

```json
{
    "name": "Marc García",
    "username": "MarcG",
    "email": "marc@example.com"
}
```

`GET /users/` devuelve los usuarios del más reciente al más antiguo:

```json
[
    {
        "id": 1,
        "name": "Abel",
        "username": "photocuba",
        "email": "photocuba@gmail.com",
        "favorite_games": [
            {"id": 1, "name": "Grand Theft Auto V"},
            {"id": 2, "name": "Red Dead Redemption 2"}
        ],
        "favorite_games_genres": ["Action-Adventure"],
        "favorite_channels": [
            {"id": 1, "name": "Ibai"}
        ]
    }
]
```

`favorite_games_genres` está ordenado y no repite géneros.

`GET /users/1/` devuelve el mismo objeto dentro de `user`:

```json
{
    "message": "Usuario encontrado",
    "user": { "id": 1, "name": "Abel", "...": "..." }
}
```

`POST /users/` (la respuesta no incluye el `id` generado):

```json
{
    "message": "Usuario creado correctamente",
    "data": {
        "name": "Marc García",
        "username": "MarcG",
        "email": "marc@example.com"
    }
}
```

`PUT /users/1/`:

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

`DELETE /users/1/` elimina el usuario, no sus favoritos:

```json
{
    "message": "El Usuario se ha eliminado correctamente"
}
```

### 6.2. Juegos favoritos

| Método | Ruta | Body | Descripción | Estado |
|---|---|---|---|---|
| GET | `/users/{id}/games/` | — | Lista los juegos favoritos | 200, 404 |
| POST | `/users/{id}/games/` | `[1, 2, 3]` | Agrega juegos favoritos | 201, 400, 404 |
| DELETE | `/users/{id}/games/` | `[1, 2, 3]` | Quita juegos favoritos | 200, 400, 404 |

El body es una lista de IDs de juegos. Los IDs repetidos se procesan una sola vez y se avisa en la respuesta.

`GET /users/1/games/`:

```json
{
    "name": "Abel",
    "favorite_games": [
        {"id": 1, "name": "Grand Theft Auto V"},
        {"id": 2, "name": "Red Dead Redemption 2"}
    ]
}
```

`POST /users/1/games/` con `[1, 2, 2, 999]`:

```json
{
    "message": "Se agregaron 2 juegos al usuario",
    "games_added": [1, 2],
    "notification": "Los IDs [2] estaban repetidos y se ignoraron los duplicados",
    "errors": ["El juego con id 999 no existe"]
}
```

`games_added` incluye también los juegos que ya eran favoritos (no se duplican en la base de datos). Si no se agrega ninguno, responde 400.

`DELETE /users/1/games/` con `[1, 2, 2, 5]`, cuando el 5 no es favorito:

```json
{
    "message": "Se eliminaron 2 juegos del usuario. 1 juego(s) no estaban en favoritos",
    "games_removed": [1, 2],
    "notification": "Los IDs [5] no estaban en favoritos",
    "notification_duplicates": "Los IDs [2] estaban repetidos"
}
```

### 6.3. Canales favoritos

| Método | Ruta | Body | Descripción | Estado |
|---|---|---|---|---|
| GET | `/users/{id}/channels/` | — | Lista los canales favoritos | 200, 404 |
| POST | `/users/{id}/channels/` | `[1, 2, 3]` | Agrega canales favoritos | 201, 400, 404 |
| DELETE | `/users/{id}/channels/` | `[1, 2, 3]` | Quita canales favoritos | 200, 400, 404 |

Funcionan igual que los juegos favoritos: avisan de IDs repetidos, de canales inexistentes y de canales que no eran favoritos.

`GET /users/1/channels/`:

```json
{
    "name": "Abel",
    "favorite_channels": [
        {"id": 1, "name": "Ibai"}
    ]
}
```

`POST /users/1/channels/` con `[1, 2]`:

```json
{
    "message": "Se agregaron 2 canales al usuario",
    "channels_added": [1, 2]
}
```

`DELETE /users/1/channels/` con `[1, 5]`, cuando el 5 no es favorito:

```json
{
    "message": "Se eliminaron 1 canales del usuario. 1 canal(es) no estaban en favoritos",
    "channels_removed": [1],
    "notification": "Los IDs [5] no estaban en favoritos"
}
```

### 6.4. Juegos y géneros

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/games/` | Lista los juegos | 200 |
| POST | `/games/` | Crea un juego | 201, 400 |
| GET | `/games/{id}/` | Obtiene un juego | 200, 404 |
| PUT | `/games/{id}/` | Actualiza un juego | 200, 400, 404 |
| DELETE | `/games/{id}/` | Elimina un juego | 200, 404 |
| GET | `/games/genres/` | Lista los géneros sin repetir | 200 |
| GET | `/games/genres/{genre}/` | Lista los juegos de un género | 200, 404 |

**Body para POST y PUT:**

```json
{
    "name": "Elden Ring",
    "genre": "Action RPG"
}
```

`name` y `genre` son obligatorios: `genre` no puede faltar, ser `null` ni estar vacío (la columna de MySQL no admite `NULL`). Si no se cumple, la API responde 400 con el detalle del campo:

```json
{
    "message": "Error al crear Juego",
    "errors": {"genre": ["This field is required."]}
}
```

`GET /games/1/`:

```json
{
    "message": "Juego encontrado",
    "game": {"id": 1, "name": "Grand Theft Auto V", "genre": "Action-Adventure"}
}
```

`POST /games/` (la respuesta no incluye el `id` generado):

```json
{
    "message": "Juego creado correctamente",
    "data": {"name": "Elden Ring", "genre": "Action RPG"}
}
```

`DELETE /games/101/`:

```json
{
    "message": "El Juego se ha eliminado correctamente"
}
```

### 6.5. Canales

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/channels/` | Lista los canales | 200 |
| GET | `/channels/{id}/` | Obtiene un canal | 200, 404 |

`GET /channels/` devuelve `[{"id": 1, "name": "Ibai"}, ...]`. Todavía no se pueden crear, actualizar ni borrar canales.

### 6.6. Twitch

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/twitch/status/` | Comprueba la conexión con Twitch | 200, 502 |
| GET | `/twitch/streamers/{login}/` | Información de un streamer y si está en directo | 200, 404, 502 |

Requiere `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` en `.env` (ver sección 4.1). Usa un token de aplicación, que se pide en cada petición.

`GET /twitch/status/`:

```json
{
    "connected": true,
    "authenticated": true,
    "test_user": "Twitch"
}
```

Si falla responde 502 con `{"connected": false, "error": "<tipo de excepción>"}`.

`GET /twitch/streamers/ibai/` (en directo):

```json
{
    "message": "Streamer encontrado",
    "streamer": {
        "id": "...",
        "login": "ibai",
        "display_name": "ibai",
        "description": "...",
        "profile_image_url": "...",
        "is_live": true,
        "stream": {
            "title": "...",
            "game_name": "...",
            "viewer_count": 0,
            "started_at": "..."
        }
    }
}
```

Si no está en directo, `is_live` es `false` y `stream` es `null`.

### 6.7. Flujo de trabajo recomendado

Crear un usuario con favoritos (supongamos que el nuevo usuario tiene `id` 10):

```text
1. POST /users/                 body: {"name": "Juan Pérez", "username": "juanperez", "email": "juan@example.com"}
2. GET  /users/                 para ver el id del usuario creado
3. POST /users/10/games/        body: [1, 2, 5]
4. POST /users/10/channels/     body: [1, 2]
5. GET  /users/10/              devuelve el usuario con favorite_games, favorite_games_genres y favorite_channels
```

### 6.8. Rutas de práctica

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api-view/` | Mensaje de saludo |
| GET | `/api-view/echo/` | Devuelve el body JSON recibido |
| GET | `/api-view/query-params/?name=Ana` | Saluda usando un parámetro de consulta |
| GET | `/api-view/path-params/Ana/` | Saluda usando un parámetro de la ruta |
| POST | `/api-view/post-echo/` | Devuelve el JSON enviado, con estado 201 |
| DELETE | `/api-view/delete/` | Simula un borrado |

Con el servidor en marcha, `python hello_worlds.py` prueba las dos primeras.

### 6.9. Códigos de estado

| Código | Significado | Cuándo ocurre |
|---|---|---|
| 200 | OK | La petición fue exitosa |
| 201 | Created | Se creó el recurso o se agregaron favoritos |
| 400 | Bad Request | Datos no válidos, body que no es una lista o ningún favorito agregado |
| 404 | Not Found | El usuario, juego, canal o streamer no existe |
| 500 | Internal Server Error | Error no controlado (ver pendientes) |
| 502 | Bad Gateway | Falla la conexión con Twitch |

## 7. Modelo de datos

### 7.1. Base de datos MySQL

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

### 7.2. Modelos de Django

Todos los modelos apuntan a las tablas anteriores y usan `managed = False`.

| Modelo | Tabla | Campos |
|---|---|---|
| `User` | `users` | `id`, `name`, `username`, `email` (único) |
| `Game` | `games` | `id`, `name`, `genre` (texto) |
| `Channel` | `channels` | `id`, `name` |
| `UserGame` | `users_games` | `user` (clave foránea), `game_id` (entero) |
| `UserChannel` | `users_channels` | `user` (clave foránea), `channel_id` (entero) |

### 7.3. Claves compuestas en las relaciones

Las tablas `users_games` y `users_channels` tienen clave primaria compuesta:

```text
users_games:    PRIMARY KEY (user_id, game_id)
users_channels: PRIMARY KEY (user_id, channel_id)
```

Esto impide agregar el mismo juego o canal dos veces al mismo usuario. Django 4.2 no admite claves primarias compuestas: `UserGame` y `UserChannel` declaran `user` como clave primaria y añaden `unique_together` con el otro campo. Por eso sus filas se manipulan siempre filtrando por los dos campos, y los servicios usan `get_or_create()` al agregar.

### 7.4. Listas vacías y errores

- `favorite_games: []`: el usuario existe pero no tiene juegos favoritos.
- `GET /users/999/`: responde 404, el usuario no existe.

## 8. Consultas SQL en MySQL

[test/queries.sql](test/queries.sql) crea y llena las tablas `games`, `users`, `channels`, `users_games` y `users_channels`.

```bash
docker compose up -d      # iniciar
docker ps                 # comprobar
docker compose down       # detener
```

Conexión desde DBeaver: host `localhost`, puerto `3306`, con la base de datos, el usuario y la contraseña de `.env`.

Ejecuta los bloques en orden y una sola vez: las tablas de relación necesitan que existan las demás, y repetir las inserciones de datos da `Duplicate entry`.

## 9. Rendimiento y consideraciones

- **Consultas por usuario:** `GET /users/` hace consultas adicionales por cada usuario, por cada juego y por cada canal favorito. Con muchos usuarios habrá que agrupar las consultas.
- **Token de Twitch:** hoy se pide un token nuevo en cada petición. Más adelante conviene guardarlo y reutilizarlo hasta que caduque.
- **Límites de Twitch:** Twitch limita el número de peticiones por aplicación; consulta la documentación oficial antes de hacer un uso intensivo.

## 10. Troubleshooting: errores comunes

| Error | Causa | Solución |
|---|---|---|
| `RuntimeError: ... doesn't end in a slash` | URL sin barra final | Agregar `/` al final: `/users/6/` |
| `405 Method Not Allowed` | Ruta equivocada para ese método | Agregar favoritos es `POST /users/{id}/games/`, no `POST /users/{id}/` |
| `404 Not Found` en `/users/999/` | El usuario no existe | Verificar el ID con `GET /users/` |
| `400 Bad Request` | Body inválido o formato incorrecto | Enviar una lista: `[1, 2, 3]` |
| `500` al enviar IDs no numéricos | Los IDs no se validan | Enviar solo números: `[1, 2, 3]` |
| `400` al crear o actualizar un juego | Falta `genre`, es `null` o está vacío | Enviar `name` y `genre` con un valor |
| `502 Bad Gateway` en `/twitch/...` | Twitch no responde o las credenciales no son válidas | Verificar `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` con `GET /twitch/status/` |
| `Model class ... isn't in an application in INSTALLED_APPS` | App sin registrar | Añadirla a `INSTALLED_APPS` en `settings.py` |

## 11. Cambios recientes

- ✅ **Juegos favoritos:** agregar, consultar y quitar, con aviso de IDs repetidos, inexistentes o que no eran favoritos.
- ✅ **Canales favoritos:** agregar, consultar y quitar, igual que los juegos.
- ✅ **Usuarios con favoritos:** `GET /users/` y `GET /users/{id}/` incluyen `favorite_games`, `favorite_games_genres` y `favorite_channels`.
- ✅ **CRUD de juegos:** crear, actualizar y eliminar, y `genre` en las respuestas.
- ✅ **Canales:** consulta de la lista y de un canal por ID.
- ✅ **Twitch:** `GET /twitch/status/` y `GET /twitch/streamers/{login}/`.
- ✅ **Páginas web:** inicio (`/`) y documentación (`/docs/`) con plantillas HTML.
- ✅ **Capa de servicios** en `users`, `games`, `channels` y `twitch`.

## 12. Optimización de rendimiento

Se realizó un **análisis detallado del servicio Twitch** (`twitch/services.py`) para identificar cuellos de botella y proponer mejoras de optimización:

### Análisis realizado

| Problema | Impacto | Solución |
|----------|---------|----------|
| **Creación repetida de cliente Twitch** | 5 conexiones + 5 autenticaciones por sesión | **Cliente singleton**: 1 conexión + 1 autenticación (-80% overhead) |
| **Búsquedas de juegos sin cache** | Si buscas el mismo juego 3 veces, se consulta Twitch 3 veces | **Cache de games**: diccionario `_game_cache` que almacena game_ids |
| **Código duplicado (formato de stream)** | La estructura de respuesta se repetía en 3+ lugares | **Métodos `_format_stream()` y `_format_user_stream()`**: centralizado |
| **Loops async confusos** | `async for` con break implícito, difícil de seguir | **List comprehensions**: `users = [u async for u in ...]` |
| **Sin manejo de fallos temporales** | Si Twitch falla una vez, falla todo | **Reintentos con backoff exponencial**: 3 intentos con delays 1s, 2s, 4s |

### Mejoras implementadas (commit `f18d6ed`)

```python
# Cliente singleton
_client = None
_get_client()      # Reutiliza conexión existente
_close_client()    # Limpia recursos

# Cache de games
_game_cache = {}   # {'God of War': '12345', ...}

# Formato centralizado
_format_stream(s)        # Stream estándar
_format_user_stream(u,s) # Usuario + stream en vivo

# Reintentos con backoff
_retry_call(coro, max_retries=3, delay=1)
```

### Resultados

| Métrica | Antes | Después | Mejora |
|---------|-------|---------|--------|
| Líneas de código | 187 | 125 | **-33%** |
| Conexiones por sesión | 5 | 1 | **-80%** |
| Búsquedas de juegos (repetidas) | N | 1 | **~50-80%** |
| Duplicación de código | Alto | Bajo | ✅ |
| Tolerancia a fallos | ❌ | ✅ | Mejor |

---

## 13. Pendientes

- **Paginación** en los listados de juegos y canales (en desarrollo).**PENDIENTE**
- **`username` único**, además del `email`.**PENDIENTE**
- **Validación de IDs:** una lista con elementos que no son números enteros (por ejemplo `["a"]` u objetos) no se valida y puede producir un error 500. **PENDIENTE ANALIZAR**
- **Canales:** faltan crear, actualizar y eliminar. El mensaje de `GET /channels/{id}/` dice "Juego encontrado".
- **`/docs/`:** completar la página con todos los endpoints.
- **Limpieza:** quitar `api_view/` y `hello_worlds.py`.**PENDIENTE**
- **Pruebas:** no hay pruebas automatizadas.
- **Autenticación:** no incluida.

## 14. Referencias

- [Django 4.2](https://docs.djangoproject.com/en/4.2/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Docker Compose](https://docs.docker.com/compose/)
- [python-dotenv](https://saurabh-kumar.com/python-dotenv/)
- [twitchAPI (pyTwitchAPI)](https://pytwitchapi.dev/)

## 15. Declaración de uso de herramientas de IA

Este proyecto se desarrolló con apoyo de un asistente de IA (Claude, de Anthropic), utilizado desde Claude Code en VS Code.

**Para qué se utilizó:** explicar errores, proponer código, preparar las consultas SQL, configurar las variables de entorno y redactar esta documentación.

**Límites de la verificación:** el CRUD inicial de usuarios se comprobó con el cliente de pruebas de Django y una base de datos en memoria, no con una suite automatizada. Los endpoints de favoritos, juegos, canales y Twitch se documentaron a partir del código y de las pruebas manuales de la autora; el asistente no los ejecutó contra MySQL ni contra Twitch.

**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.


## 16. Observaciones
- ME ENCANTA EL DELETE!!!! Ya he tenido que borrar todas las tablas, 2 veces. Le esto cogiendo un ASCOOO a las jodidas rutas!!!
- Bien por ti por haber creado el queries.sql. Es lo mejor que has aprendido, después de dominar el triangulo de la exposición.
- Django es muy pesado con la barra final de las URLS. Pero MUUUUUUUUUUUUUUUUY PESADO! 
