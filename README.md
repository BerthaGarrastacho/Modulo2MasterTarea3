# API de usuarios y juegos con Django

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 3 Módulo 2 |
| Versión | 0.0.6 |
| Fecha de inicio | 15 de diciembre de 2026 |
| Última actualización | 20 de diciembre de 2026 |
| Estado | API de usuarios con juegos y canales favoritos, CRUD de juegos, consulta de canales e integración con Twitch |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git |

API REST desarrollada con **Django 4.2** y **Django REST Framework**, conectada a MySQL. Proporciona un CRUD de usuarios y de juegos, la gestión de los juegos y canales favoritos de cada usuario, la consulta de canales y géneros, y una integración con la API de Twitch para consultar streamers y streams en directo, también a partir de los favoritos de cada usuario. Incluye una página de inicio (`/`) y una página de documentación (`/docs/`).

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
├── users/               # Usuarios y sus favoritos: modelos, servicio, serializer, vistas y rutas
├── games/               # Juegos y géneros: modelo, servicio, serializer, vistas y rutas
├── channels/            # Canales: modelo, servicio, serializer, vistas y rutas
├── twitch/              # Integración con la API de Twitch: servicio, vistas y rutas
├── templates/           # Páginas HTML: home.html y docs.html
├── modelation-db/       # queries.sql: esquema y datos para MySQL
├── requests/            # Colección de Postman con las peticiones de la API
├── docker-compose.yml   # Contenedor de MySQL
├── requieremets.txt     # Dependencias
├── .vscode/launch.json  # Configuraciones de depuración de VS Code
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

Las tablas `users`, `games`, `channels`, `users_games` y `users_channels` **no las crea `migrate`** (`managed = False`). Antes de usar la API hay que ejecutar [modelation-db/queries.sql](modelation-db/queries.sql) en la base de datos (ver sección 8).

El servidor queda en `http://localhost:8000/`. Se detiene con `Control + C`.

`ALLOWED_HOSTS` está vacío: con `DJANGO_DEBUG=True` solo se aceptan peticiones locales, y con `False` `runserver` no arranca hasta que se configure.

En VS Code, `.vscode/launch.json` permite arrancar el servidor, lanzar los tests, depurar el archivo abierto o conectarse a un proceso en el puerto 5678 (**Run and Debug**).

`python manage.py check` muestra dos avisos `fields.W342` en `UserGame` y `UserChannel`. Son consecuencia de la solución para las claves compuestas (sección 7.3).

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

- Django usa las tablas definidas en `modelation-db/queries.sql`, con `managed = False`.
- Los datos guardados antes en `db.sqlite3` no se copian a MySQL.
- Si aparece `Access denied`, revisa `.env`: MySQL crea el usuario y la contraseña solo la primera vez que arranca.

## 5. Páginas web

| Ruta | Descripción |
|---|---|
| `/` | Página de inicio con un enlace a la documentación |
| `/docs/` | Documentación de todos los endpoints, con ejemplos de body, respuestas y errores |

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
| GET | `/twitch/users/{id}/channels/info/` | Información en Twitch de los canales favoritos del usuario | 200, 404, 502 |
| GET | `/twitch/users/{id}/channels/onlive/` | Qué canales favoritos están en directo | 200, 404, 502 |
| GET | `/twitch/users/{id}/games-fav/onlive/` | Streams en directo de los juegos favoritos del usuario | 200, 404, 502 |
| GET | `/twitch/streams/{genre}/onlive/` | Hasta 10 streams con más espectadores de un género | 200, 502 |

Requiere `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` en `.env` (ver sección 4.1). Usa un token de aplicación; el cliente se crea en la primera petición y se reutiliza mientras el servidor sigue en marcha.

#### Estado y streamer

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
        "broadcaster_type": "partner",
        "created_at": "...",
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

#### Canales favoritos del usuario

El nombre de cada canal favorito se usa como `login` de Twitch (sin espacios en los extremos y en minúsculas). Los que Twitch no reconoce como `login` no aparecen como encontrados.

`GET /twitch/users/1/channels/info/` devuelve, por cada canal encontrado, el mismo objeto que `streamer`:

```json
{
    "User": "Abel",
    "Favorite channels Information": [{"login": "ibai", "is_live": false, "stream": null, "...": "..."}],
    "not_found": []
}
```

Si el usuario no tiene canales favoritos, las claves cambian: `{"name": "Abel", "channels": [], "not_found": []}`.

`GET /twitch/users/1/channels/onlive/`:

```json
{
    "user": "Abel",
    "total_live": 1,
    "live": [
        {
            "login": "ibai",
            "display_name": "ibai",
            "title": "...",
            "game_name": "...",
            "viewer_count": 0,
            "started_at": "...",
            "game_id": "...",
            "language": "es"
        }
    ],
    "offline": ["auronplay"]
}
```

`offline` incluye también los nombres que no existen en Twitch. Sin canales favoritos devuelve `{"user": "Abel", "live": [], "offline": []}`.

#### Juegos favoritos del usuario

`GET /twitch/users/1/games-fav/onlive/` busca cada juego por nombre en las categorías de Twitch, toma el primer resultado (puede no ser el juego exacto) y devuelve sus streams:

```json
{
    "user": "Abel",
    "favorite_games": [
        {"name": "Grand Theft Auto V", "total_live": 1, "streams": [{"login": "...", "viewer_count": 0, "...": "..."}]}
    ],
    "total_live_across_games": 1,
    "not_found": []
}
```

#### Streams por género

`GET /twitch/streams/{genre}/onlive/` (por ejemplo `/twitch/streams/chess/onlive/`) no usa la base de datos:

1. Busca las categorías de Twitch cuya búsqueda coincide con `genre`.
2. Las cruza con las 100 categorías con más espectadores.
3. Devuelve hasta 10 streams de las que coinciden.

```json
{
    "genre": "chess",
    "categories_found": 1,
    "total_live": 10,
    "top_10_streams": [{"login": "...", "game_name": "Chess", "viewer_count": 0, "...": "..."}]
}
```

`total_live` es el número de streams devueltos (máximo 10), no el total en directo. No se corresponde con el campo `genre` de la tabla `games`: un género como `Action-Adventure` puede no coincidir con ninguna categoría. Si ninguna coincidencia está en el top 100, la lista llega vacía.

### 6.7. Flujo de trabajo recomendado

Crear un usuario con favoritos (supongamos que el nuevo usuario tiene `id` 10):

```text
1. POST /users/                 body: {"name": "Juan Pérez", "username": "juanperez", "email": "juan@example.com"}
2. GET  /users/                 para ver el id del usuario creado
3. POST /users/10/games/        body: [1, 2, 5]
4. POST /users/10/channels/     body: [1, 2]
5. GET  /users/10/              devuelve el usuario con favorite_games, favorite_games_genres y favorite_channels
```

### 6.8. Colección de Postman

[requests/DjangoTarea1.postman_collection.json](requests/DjangoTarea1.postman_collection.json) contiene una petición por cada endpoint de las secciones 6.1 a 6.6, agrupadas en `REQ Users`, `REQ Games`, `REQ Channels` y `REQ TWITCH`, más `GET HOME` y `GET DOCS`.

1. En Postman: **Import** y selecciona el archivo.
2. Arranca el servidor (`python manage.py runserver`): todas las peticiones apuntan a `http://localhost:8000`.
3. Cambia el valor de las variables de ruta (`:id`, `:genre`, `:login`) en la pestaña **Params** de cada petición.

El body de las peticiones `POST` y `PUT` lleva el caso que funciona y, comentados con `//`, los casos de error ya probados. Postman no admite comentarios en JSON: antes de enviar, borra los que no uses. Las notas de cada petición están en su descripción.

### 6.9. Códigos de estado

| Código | Significado | Cuándo ocurre |
|---|---|---|
| 200 | OK | La petición fue exitosa |
| 201 | Created | Se creó el recurso o se agregaron favoritos |
| 400 | Bad Request | Datos no válidos, body que no es una lista o ningún favorito agregado |
| 404 | Not Found | El usuario, juego, canal o streamer no existe |
| 500 | Internal Server Error | Error no controlado (ver secciones 10 y 13) |
| 502 | Bad Gateway | Falla la conexión con Twitch |

## 7. Modelo de datos

### 7.1. Base de datos MySQL

Esquema definido en [modelation-db/queries.sql](modelation-db/queries.sql).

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

[modelation-db/queries.sql](modelation-db/queries.sql) crea y llena las tablas `games`, `users`, `channels`, `users_games` y `users_channels`.

```bash
docker compose up -d      # iniciar
docker ps                 # comprobar
docker compose down       # detener
```

Conexión desde DBeaver: host `localhost`, puerto `3306`, con la base de datos, el usuario y la contraseña de `.env`.

Ejecuta los bloques en orden y una sola vez: las tablas de relación necesitan que existan las demás, y repetir las inserciones de datos da `Duplicate entry`.

## 9. Rendimiento y consideraciones

- **Consultas por usuario:** `GET /users/` hace consultas adicionales por cada usuario, por cada juego y por cada canal favorito. Los endpoints `/twitch/users/{id}/...` cargan los favoritos de la misma forma.
- **Cliente de Twitch:** se reutiliza entre peticiones; no se vuelve a autenticar en cada una.
- **Cache de juegos:** el ID de categoría de cada juego buscado se guarda en memoria, incluso si no se encontró. Se vacía al reiniciar el servidor.
- **Paginación de Twitch:** `games-fav/onlive/` no limita cuántos streams recorre (ver sección 6.6).
- **Máximo de 100:** Twitch admite hasta 100 logins o IDs por petición; el código no divide las listas más largas.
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
| `500` al abrir un endpoint en el navegador | Falta `rest_framework` en `INSTALLED_APPS` | Usar Postman o `curl` |
| `500` al guardar un juego con un `genre` largo | La columna admite 50 caracteres y el modelo 150 | Usar 50 caracteres o menos |
| `502 Bad Gateway` en `/twitch/...` | Twitch no responde o las credenciales no son válidas | Verificar `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` con `GET /twitch/status/` |
| `ModuleNotFoundError: No module named 'api_view'` | `settings.py` y `urls.py` aún incluyen la app eliminada | Quitar `'api_view'` de `INSTALLED_APPS` y la ruta `api-view/` de `api_server/urls.py` |
| `Model class ... isn't in an application in INSTALLED_APPS` | App sin registrar | Añadirla a `INSTALLED_APPS` en `settings.py` |

## 11. Cambios recientes

- ✅ **Juegos favoritos:** agregar, consultar y quitar, con aviso de IDs repetidos, inexistentes o que no eran favoritos.
- ✅ **Canales favoritos:** agregar, consultar y quitar, igual que los juegos.
- ✅ **Usuarios con favoritos:** `GET /users/` y `GET /users/{id}/` incluyen `favorite_games`, `favorite_games_genres` y `favorite_channels`.
- ✅ **CRUD de juegos:** crear, actualizar y eliminar, y `genre` en las respuestas.
- ✅ **Canales:** consulta de la lista y de un canal por ID.
- ✅ **Twitch:** `GET /twitch/status/` y `GET /twitch/streamers/{login}/`.
- ✅ **Twitch y favoritos:** información y directos de los canales favoritos, y streams de los juegos favoritos.
- ✅ **Twitch por género:** `GET /twitch/streams/{genre}/onlive/`.
- ✅ **Páginas web:** inicio (`/`) y documentación (`/docs/`) con plantillas HTML; la documentación recoge ya todos los endpoints.
- ✅ **Colección de Postman** actualizada: URLs con barra final, `GET /users/{id}/channels/`, `games-fav/onlive/` y `streams/{genre}/onlive/`, y sin la ruta inexistente `fav-ONLIVE-list`.
- ✅ **Limpieza:** eliminados `api_view/`, `hello_worlds.py` y `req.txt`.
- ✅ **Capa de servicios** en `users`, `games`, `channels` y `twitch`.

## 12. Optimización de rendimiento

Cambios aplicados a `twitch/services.py` (commit `f18d6ed`):

| Problema | Solución | Estado |
|---|---|---|
| Se creaba un cliente y se autenticaba en cada petición | Cliente compartido (`_get_client()`) | ✅ En uso |
| Cada búsqueda de un juego consultaba Twitch | Cache en memoria (`_game_cache`) | ✅ En uso |
| El formato de la respuesta estaba repetido | `_format_stream()` y `_format_user_stream()` | ✅ En uso |

---

## 13. Pendientes

- **Paginación** en los listados de juegos y canales (en desarrollo).**PENDIENTE**
- **`username` único**, además del `email`.**PENDIENTE**
- **Validación de IDs:** una lista con elementos que no son números enteros (por ejemplo `["a"]` u objetos) no se valida y puede producir un error 500. **PENDIENTE ANALIZAR**
- **Límite en `games-fav/onlive/`:** cortar la paginación de streams. **PENDIENTE ANALIZAR**
- **Canales:** faltan crear, actualizar y eliminar. El mensaje de `GET /channels/{id}/` dice "Juego encontrado".
- **Referencias a `api_view`:** `api_server/settings.py` (`INSTALLED_APPS`) y `api_server/urls.py` siguen apuntando a la app borrada; hasta quitarlas, el servidor no arranca (`ModuleNotFoundError: No module named 'api_view'`). **PENDIENTE**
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

**Límites de la verificación:** 
El CRUD inicial de usuarios se comprobó con el cliente de pruebas de Django y una base de datos en memoria, no con una suite automatizada. Los endpoints de favoritos, juegos, canales y Twitch se documentaron a partir del código y de las pruebas manuales de la autora; el asistente no los ejecutó contra MySQL ni contra Twitch.

**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.


## 16. Observaciones
- ME ENCANTA EL DELETE!!!! Ya he tenido que borrar todas las tablas, 2 veces. Le esto cogiendo un ASCOOO a las jodidas rutas!!!
- Bien por ti por haber creado el queries.sql. Es lo mejor que has aprendido, después de dominar el triangulo de la exposición.
- Django es muy pesado con la barra final de las URLS. Pero MUUUUUUUUUUUUUUUUY PESADO!
