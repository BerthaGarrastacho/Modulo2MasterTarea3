# API de usuarios y juegos con Django

## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 3 Módulo 2 |
| Versión | 0.0.4 |
| Fecha de inicio | 15 de diciembre de 2026 |
| Última actualización | 18 de diciembre de 2026 |
| Estado | API de usuarios y canales con favoritos; API Twitch; consulta de juegos |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git |

API REST desarrollada con **Django 4.2** y **Django REST Framework**. Proporciona un CRUD de usuarios, la gestión de sus juegos y canales favoritos, consulta de juegos y géneros, e integración con la API de Twitch para obtener información de streamers. Conectado a MySQL. Incluye rutas de práctica sobre peticiones HTTP.

## 2. Tecnologías

| Tecnología | Utilización |
|---|---|
| Python 3.9 | Lenguaje del backend |
| Django 4.2 | Framework web: rutas, modelos y migraciones |
| Django REST Framework | Vistas y serializers de la API |
| MySQL (Docker) | Base de datos de Django y de las consultas SQL de práctica |
| PyMySQL | Conector entre Django y MySQL |
| python-dotenv | Carga de variables desde `.env` |
| twitchAPI | Cliente de la API Helix de Twitch, OAuth y EventSub (asíncrono) |

Herramientas: VS Code, Git y GitHub, Postman, DBeaver.

## 3. Estructura del proyecto

```text
Modulo2MasterTarea3/
├── api_server/          # Configuración del proyecto (settings y rutas principales)
├── api_view/            # Rutas de práctica: parámetros, body y métodos HTTP. Se usa para testear cosas, OJO hay que quitarla.
├── users/               # Usuarios y canales/juegos favoritos: modelos, servicio, vistas y rutas
├── games/               # Juegos y géneros: modelo, servicio, vistas y rutas
├── channels/            # Canales: modelo, servicio, serializer, vistas y rutas
├── twitch/              # Integración con API de Twitch: servicio y vistas
├── test/queries.sql     # Consultas SQL para MySQL
├── hello_worlds.py      # Cliente de prueba con requests Se usa para testear cosas, OJO hay que quitarla.
├── docker-compose.yml   # Contenedor de MySQL
├── requieremets.txt     # Dependencias
├── .env.example         # Plantilla de variables de entorno
└── manage.py
```

La lógica de acceso a datos está en la capa de servicios (`users/service.py`, `games/services.py`, `channels/services.py` y `twitch/services.py`); las vistas reciben la petición y construyen la respuesta. Los servicios retornan diccionarios (no QuerySets) para más control sobre la respuesta.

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

Las tablas `users`, `games` y `users_games` **no las crea `migrate`** (`managed = False`). Antes de usar la API hay que ejecutar [test/queries.sql](test/queries.sql) en la base de datos (ver sección 7).

El servidor queda en `http://localhost:8000/`. Se detiene con `Control + C`.

Después de cambiar un modelo:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4.3. Superusuario para acceder al admin

Para acceder al panel de administración (`/admin/`), necesitas crear un superusuario:

```bash
python manage.py createsuperuser
```

Te pedirá:
- **Username**: nombre de usuario (ejemplo: `admin`)
- **Email**: correo (ejemplo: `admin@example.com`)
- **Password**: contraseña (mínimo 8 caracteres, no puede ser muy simple)

Luego accede a:
```
http://localhost:8000/admin/
```

E ingresa con las credenciales que creaste.

**Nota:** Las credenciales se guardan en la base de datos MySQL, no en `.env`.

### 4.5. Conexión de Django con MySQL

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

- Django usa las tablas `users`, `games` y `users_games` definidas en `test/queries.sql`, con `managed = False`.
- Los datos guardados antes en `db.sqlite3` no se copian a MySQL.
- Si aparece `Access denied`, revisa `.env`: MySQL crea el usuario y la contraseña solo la primera vez que arranca.

## 5. Endpoints

**Usa siempre la barra final en la URL** (`/users/1/`, no `/users/1`). La ruta es `users/`, en plural.

### 5.1. Usuarios

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/users/` | Lista los usuarios con sus juegos y géneros favoritos | 200 |
| POST | `/users/` | Crea un usuario | 201, 400 (datos no válidos) |
| GET | `/users/{id}/` | Obtiene un usuario con sus juegos y géneros favoritos | 200, 404 |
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
        "favorite_games_genres": ["Action-Adventure"]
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

`DELETE /users/1/`:

```json
{
    "message": "El Usuario se ha eliminado correctamente"
}
```

### 5.2. Juegos favoritos

| Método | Ruta | Body | Descripción | Estado |
|---|---|---|---|---|
| GET | `/users/{id}/games/` | — | Lista los juegos favoritos | 200, 404 |
| POST | `/users/{id}/` | `[1, 2, 3]` | Agrega juegos favoritos | 201, 400, 404 |
| DELETE | `/users/{id}/games/` | `[1, 2, 3]` | Quita juegos favoritos | 200, 400, 404 |

### 5.3. Canales favoritos

| Método | Ruta | Body | Descripción | Estado |
|---|---|---|---|---|
| GET | `/users/{id}/channels/` | — | Lista los canales favoritos | 200, 404 |
| POST | `/users/{id}/channels/` | `[1, 2, 3]` | Agrega canales favoritos | 201, 400, 404 |

### 5.4. Twitch (streamers en directo)

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/twitch/status/` | Verifica la conexión con Twitch | 200, 502 |
| GET | `/twitch/streamers/{login}/` | Obtiene info del streamer (en directo o no) | 200, 404, 502 |

Respuesta de `/twitch/streamers/ibai/`:

```json
{
    "message": "Streamer encontrado",
    "streamer": {
        "id": "26936415",
        "login": "ibai",
        "display_name": "ibai",
        "is_live": true,
        "stream": {
            "title": "TÍTULO DEL STREAM",
            "game_name": "Just Chatting",
            "viewer_count": 15000,
            "started_at": "2026-12-18T14:30:00Z"
        }
    }
}
```

**Credenciales:** Requiere `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` en `.env` (ver sección 4.1).

### 5.5. Juegos y géneros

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

`POST /users/1/` con `[1, 2, 2, 999]`:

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

### 5.6. Juegos y géneros

| Método | Ruta | Descripción | Estado |
|---|---|---|---|
| GET | `/games/` | Lista los juegos (`id` y `name`) | 200 |
| GET | `/games/{id}/` | Obtiene un juego | 200, 404 |
| GET | `/games/genres/` | Lista los géneros sin repetir | 200 |
| GET | `/games/genres/{genre}/` | Lista los juegos de un género | 200, 404 |

`GET /games/1/`:

```json
{
    "message": "Juego encontrado",
    "game": {"id": 1, "name": "Grand Theft Auto V"}
}
```

## 5.8. Flujo de trabajo recomendado

Crear un usuario completo con favoritos:

```bash
# 1. Crear usuario
POST /users/
Body: {
    "name": "Juan Pérez",
    "username": "juanperez",
    "email": "juan@example.com"
}
# Respuesta: 201 Created, con el usuario creado

# 2. Obtener el ID del usuario (supongamos id=10)

# 3. Agregar juegos favoritos
POST /users/10/games/
Body: [1, 2, 5]
# Respuesta: 201 Created con games_added: [1, 2, 5]

# 4. Agregar canales favoritos
POST /users/10/channels/
Body: [10, 15]
# Respuesta: 201 Created con channels_added: [10, 15]

# 5. Ver usuario con sus favoritos
GET /users/10/
# Respuesta: 200 OK con favorite_games, favorite_games_genres y favorite_channels
```

### 5.7. Rutas de práctica

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api-view/` | Mensaje de saludo |
| GET | `/api-view/echo/` | Devuelve el body JSON recibido |
| GET | `/api-view/query-params/?name=Ana` | Saluda usando un parámetro de consulta |
| GET | `/api-view/path-params/Ana/` | Saluda usando un parámetro de la ruta |
| POST | `/api-view/post-echo/` | Devuelve el JSON enviado, con estado 201 |
| DELETE | `/api-view/delete/` | Simula un borrado |

Con el servidor en marcha, `python hello_worlds.py` prueba las dos primeras.

## 7. Modelos y relaciones

### 7.1. Claves compuestas en las relaciones

Las tablas `users_games` y `users_channels` tienen claves primarias compuestas:

```
users_games: PRIMARY KEY (user_id, game_id)
users_channels: PRIMARY KEY (user_id, channel_id)
```

Esto evita duplicados: no puedes agregar el mismo juego dos veces al mismo usuario. Django maneja esto con `unique_together` en el modelo y `get_or_create()` en el servicio.

**Consulta equivalente en SQL:**
```sql
SELECT * FROM users_games WHERE user_id = 6 AND game_id = 5;
```

### 7.2. Devoluciones de None vs listas vacías

- `favorite_games: []` — El usuario existe pero no tiene juegos favoritos.
- `favorite_games: null` (en algunas respuestas de error) — Error o dato no disponible.
- `GET /users/999/` — 404, el usuario no existe (no es `null`).

## 8. Modelo de datos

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

Los tres modelos apuntan a las tablas anteriores y usan `managed = False`.

| Modelo | Tabla | Campos |
|---|---|---|
| `User` | `users` | `id`, `name`, `username`, `email` (único) |
| `Game` | `games` | `id`, `name`, `genre` (texto) |
| `UserGame` | `users_games` | `user` (clave foránea), `game_id` (entero) |

La tabla `users_games` tiene clave primaria compuesta, que Django 4.2 no admite. `UserGame` declara `user` como clave primaria y añade `unique_together` sobre `user` y `game_id`; por eso sus filas se manipulan siempre filtrando por los dos campos.

## 9. Consultas SQL en MySQL

[test/queries.sql](test/queries.sql) crea y llena las tablas `games`, `users`, `channels`, `users_games` y `users_channels`. La API usa `users`, `games` y `users_games`; `channels` y `users_channels` todavía no se usan desde Django.

```bash
docker compose up -d      # iniciar
docker ps                 # comprobar
docker compose down       # detener
```

Conexión desde DBeaver: host `localhost`, puerto `3306`, con la base de datos, el usuario y la contraseña de `.env`.

Ejecuta los bloques en orden y una sola vez: las tablas de relación necesitan que existan las demás, y repetir las inserciones de datos da `Duplicate entry`.

## 10. Rendimiento y consideraciones

### N+1 queries en `GET /users/`

Cada usuario dispara dos consultas adicionales: una por sus juegos favoritos, otra por sus canales. Con 100 usuarios son 200 consultas extra.

```python
# Mejora futura: usar select_related() o prefetch_related()
users = User.objects.prefetch_related('usergame_set', 'userchannel_set')
```

### Límites de Twitch

- **Rate limit:** 120 peticiones por minuto por cliente.
- **Duración del token:** El token de aplicación (`client_credentials`) es válido durante ~60 días.
- **Caducidad:** Si el token caduca, `GET /twitch/streamers/...` responde 502.

### Mejoras recomendadas

1. Cachear el token de Twitch en lugar de pedir uno en cada petición.
2. Usar `select_related()` y `prefetch_related()` para evitar N+1 queries.
3. Agregar índices en `user_id` y `game_id` en la tabla `users_games`.
4. Validar que los IDs en el body sean números (hoy puede causar un 500).

## 12. Cambios recientes

- ✅ **Canales favoritos:** agregar, consultar, como los juegos. Endpoints `/users/{id}/channels/`.
- ✅ **Usuarios con favoritos:** `GET /users/` y `GET /users/{id}/` incluyen `favorite_channels`, `favorite_games` y `favorite_games_genres`.
- ✅ **API de Twitch:** `GET /twitch/streamers/{login}/` obtiene info del streamer (en directo o no).
- ✅ **Verificación de conexión:** `GET /twitch/status/` comprueba autenticación con Twitch.
- ✅ **Capa de servicios** en `users`, `games`, `channels` y `twitch`.
- ✅ **CRUD de usuarios** conectado a MySQL; `email` es único.

## 13. Pendientes

- **Paginación** en los listados de juegos y canales (en desarrollo).**PENDIENTE**
- **`username` único**, además del `email`.**PENDIENTE**
- **Validación de IDs:** una lista con elementos que no son números enteros (por ejemplo `["a"]` u objetos) no se valida y puede producir un error 500. **PENDIENTE ANALIZAR**
- **Limpieza:** quitar `api_view/` y `hello_worlds.py`.**PENDIENTE**
- **Pruebas:** no hay pruebas automatizadas.
- **Autenticación:** no incluida.

## 11. Troubleshooting: errores comunes

| Error | Causa | Solución |
|---|---|---|
| `RuntimeError: ... doesn't end in a slash` | URL sin barra final | Agregar `/` al final: `/users/6/` |
| `500 error al enviar lista con strings` | Los IDs deben ser números | Enviar `[1, 2, 3]` no `["1", "2", "3"]` |
| `404 Not Found` en `/users/999/` | El usuario no existe | Verificar el ID con `GET /users/` |
| `400 Bad Request` | Body inválido o formato incorrecto | Revisar que sea una lista: `[1, 2, 3]` |
| `502 Bad Gateway` en `/twitch/...` | Twitch no responde o credenciales inválidas | Verificar `TWITCH_CLIENT_ID` y `TWITCH_CLIENT_SECRET` |
| `TypeError: 'staticmethod' object is not callable` | Decorador `@staticmethod` duplicado | Revisar definición del método |

**Verificar estado:**
- Para usuarios: `GET /users/` lista todos.
- Para canales: `GET /channels/` lista todos.
- Para Twitch: `GET /twitch/status/` comprueba autenticación.

## 14. Referencias

- [Django 4.2](https://docs.djangoproject.com/en/4.2/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Docker Compose](https://docs.docker.com/compose/)
- [python-dotenv](https://saurabh-kumar.com/python-dotenv/)

## 15. Declaración de uso de herramientas de IA

Este proyecto se desarrolló con apoyo de un asistente de IA (Claude, de Anthropic), utilizado desde Claude Code en VS Code.

**Para qué se utilizó:** explicar errores, proponer código, preparar las consultas SQL, configurar las variables de entorno y redactar esta documentación.

**Límites de la verificación:** el CRUD inicial de usuarios se comprobó con el cliente de pruebas de Django y una base de datos en memoria, no con una suite automatizada. Los endpoints de juegos y favoritos se documentaron a partir del código. El asistente no ejecutó las consultas SQL en MySQL.

**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.


## 12. Observaciones
- ME ENCANTA EL DELETE!!!! Ya he tenido que borrar todas las tablas, 2 veces. Le esto cogiendo un ASCOOO a las jodidas rutas!!!
- Bien por ti por haber creado el queries.sql. Es lo mejor que has aprendido, después de dominar el triangulo de la exposición.
- Django es muy pesado con la barra final de las URLS. Pero MUUUUUUUUUUUUUUUUY PESADO! 