# Modulo2MasterTarea3

# Clonar el repositorio
git clone https://github.com/berthagr/Modulo2MasterTarea2.git

# Acceder al directorio
cd Modulo2MasterTarea2

# Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
venv/bin/pip install fastapi "uvicorn[standard]" mysql-connector-python python-dotenv pydantic

# ejecutar el server. se crea la carpeta con su estructura y el fime manage.py
django-admin startproject api_server .

# para lanzar el server
python manage.py runserver

# para crear un nuevo app
python manage.py startapp nameApp

# para migrar cambios en los modelos de datos
<!-- python manage.py makemigrations users games -->
python manage.py makemigrations appName appName appName
python manage.py migrate

# 📘 API de Gestión de productos y pedidos


## 1. Información general

| Campo | Descripción |
|---|---|
| Nombre del proyecto | Tarea 3 Módulo 2 |
| Versión | 0.0.1 |
| Fecha de inicio | Martes 15, diciembre, 26 |
| Última actualización | Martes 15, diciembre, 26 |
| Estado | Estructura base y configuraciones - Fase 1 |
| Autor(es) | Bertha I. Garrastacho Reyes |
| Repositorio | https://github.com/BerthaGarrastacho/Modulo2MasterTarea3.git |

### 1.1. Descripción

El proyecto presenta una API desarrollada con FastAPI y Python. Permite registrar y administrar usuarios en MySQL, consultar el catálogo de juegos, asociar juegos favoritos a un usuario y obtener los streams en vivo de sus streamers favoritos desde la API de Twitch.

### 1.2. Objetivos

- Objetivo general: Gestionar información de usuarios y sus juegos favoritos, relacionándolos con los streams en vivo de la plataforma Twitch.
- Objetivos específicos:
  - Desarrollar un CRUD para gestionar los datos de los usuarios.
  - Consultar el catálogo de juegos, ordenado y agrupado por género.
  - Asociar juegos favoritos a cada usuario.
  - Conectar la API con la API de terceros de Twitch para obtener streams por juego.

### 1.3. Alcance del proyecto

**Incluye:**
- CRUD para gestionar datos de los usuarios: GET ALL, POST, PUT, DELETE.
- Registro de juegos favoritos por usuario.
- Listado de juegos ordenado por género y nombre, y agrupado por género.
- Consulta de los canales favoritos de un usuario con sus streams en vivo en Twitch.

**No incluye:**
- Autenticación de usuarios.
- Pruebas unitarias automatizadas.

---

## 2. Requisitos del proyecto

### 2.1. Requisitos funcionales

| ID | Requisito | Estado |
|---|---|---|
| RF-01 | CRUD de gestión de usuarios | Listo |
| RF-02 | Base de datos MySQL | Listo |
| RF-03 | Gestión de juegos favoritos por usuario | Listo |
| RF-04 | Consulta de streams en vivo de Twitch por juego | Listo |

## 3. Tecnologías y herramientas

### 3.1. Stack tecnológico

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje del backend |
| FastAPI | Framework de la API REST |
| MySQL | Base de datos relacional |
| Pydantic | Validación de modelos de datos |
| twitchAPI | Cliente de la API de Twitch |

### 3.2. Herramientas utilizadas

- Editor de código: VSC
- Control de versiones: GIT - GITHUB
- Gestión de bases de datos: MySQL - dBeaver
- Testing: POSTMAN
- Despliegue: -
- Otras herramientas: CLAUDE

---

## 4. Arquitectura del proyecto

### 4.1. Descripción de la arquitectura

El proyecto utiliza una arquitectura en capas basada en cliente-servidor y una API REST.
El cliente de pruebas, Postman, envía solicitudes HTTP al backend desarrollado con FastAPI. El módulo principal `main.py` expone las rutas y controla las operaciones sobre usuarios, juegos y favoritos.

Las operaciones utilizan `DatabaseConnection` para establecer la conexión con MySQL y ejecutar consultas SQL con parámetros `%s`. Los modelos Pydantic `User`, `Genre` y `Games` validan y estructuran los datos antes de devolverlos. Para las consultas a Twitch, el módulo `twitch/twitch.py` utiliza `twitchAPI` para buscar la categoría de un juego y sus streams en vivo. Las variables de configuración sensibles se cargan desde el archivo `.env` mediante `python-dotenv`.

Durante la creación de la base de datos, se establecieron reglas para cada columna. Los campos obligatorios fueron definidos como `NOT NULL`, se configuró el identificador `id` como clave primaria y con incremento automático, y se definieron restricciones de longitud y formato para los datos de nombre, usuario y correo electrónico. Estas reglas garantizan la integridad de la información almacenada y complementan las validaciones realizadas por Pydantic antes de enviar los datos al servidor.

### 4.2. Diagrama de arquitectura

```mermaid
flowchart TD
    A[Usuario / Cliente API] -->|HTTP JSON| B[FastAPI]
    B --> C[main.py]
    C --> D[DatabaseConnection]
    D -->|MySQL Connector| E[(MySQL: user-ph)]
    C --> F[twitch/twitch.py]
    F -->|twitchAPI| G[API de Twitch]
    H[Postman] -->|GET, POST, PUT, DELETE| B
```

### 4.3. Estructura de directorios

```text
Modulo2MasterTarea1/
├── main.py                  # Aplicación FastAPI y rutas
├── config/
│   └── connections.py       # Gestión de la conexión a MySQL
├── database/
│   └── database.py          # Consultas SQL de usuarios, juegos y canales
├── models/
│   ├── modelUser.py         # Modelo Pydantic User
│   └── modelGenres.py       # Modelos Pydantic Genre y Games
├── services/
│   ├── users/users.py       # Lógica de usuarios y página principal
│   ├── games/games.py       # Lógica de juegos y favoritos de juegos
│   ├── channels/channel.py  # Lógica de canales y favoritos en vivo
│   └── twitch/twitch.py     # Consultas a la API de Twitch
├── docs/
│   └── readme.md            # Documentación del proyecto
├── docker-compose.yml       # Contenedor de MySQL
├── venv/                    # Entorno virtual de Python
├── .env                     # Variables privadas de conexión y de Twitch
└── .gitignore
```

### 4.4. Descripción de módulos

| Módulo | Responsabilidad | Descripción |
|---|---|---|
| `main.py` | Interfaz HTTP y operaciones | Inicializa FastAPI, muestra la página principal y gestiona las rutas de usuarios, juegos y favoritos. |
| `config/connections.py` | Conexión con la base de datos | Carga las variables de entorno y crea la conexión reutilizable mediante `mysql.connector`. |
| `models/modelUser.py` | Validación de datos | Define el modelo `User` y sus restricciones de nombre, usuario y correo electrónico con Pydantic. |
| `models/modelGenres.py` | Estructura de respuesta | Define `Games` (id y nombre de un juego) y `Genre` (género con su lista de juegos). |
| `services/users/users.py` | Lógica de usuarios | Consulta y modifica usuarios, y devuelve sus juegos y canales favoritos en `GET /users`. |
| `services/games/games.py` | Lógica de juegos | Catálogo de juegos, agrupación por género y favoritos de juegos. |
| `services/channels/channel.py` | Lógica de canales | Listado de canales, canales favoritos del usuario y canales favoritos en vivo. |
| `services/twitch/twitch.py` | Integración con Twitch | Busca la categoría de un juego, obtiene streams por juego y consulta qué canales (por login) están en vivo con `twitchAPI`. |
| `database/database.py` | Acceso a datos | Funciones SQL reutilizables para usuarios, juegos y canales. |
| `docs/readme.md` | Documentación técnica | Describe los objetivos, tecnologías, arquitectura, instalación y uso del proyecto. |
| `.env` | Configuración privada | Contiene los datos de conexión a MySQL y las credenciales de la aplicación de Twitch. |

---

## 5. Instalación y configuración

### 5.1. Requisitos previos

- Python 3.9 o una versión compatible.
- Entorno virtual de Python.
- MySQL Server o MySQL en ejecución.
- Cliente de MySQL, como dBeaver, MySQL Workbench o JetBrains DataGrip.
- Docker y Docker Compose, si se utiliza la configuración incluida para MySQL.
- Una aplicación registrada en la consola de desarrolladores de Twitch, para obtener el `Client ID` y el `Client Secret`.
- Git para clonar y gestionar el repositorio.
- Postman o un navegador para probar `/docs` y las rutas de la API.

### 5.2. Instalación

```bash
# Clonar el repositorio
git clone https://github.com/berthagr/Modulo2MasterTarea1.git

# Acceder al directorio
cd Modulo2MasterTarea1

# Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
venv/bin/pip install fastapi "uvicorn[standard]" mysql-connector-python python-dotenv pydantic twitchAPI
```

### 5.2.1. Configuración de MySQL con Docker Compose

El proyecto incluye el archivo `docker-compose.yml`, que crea un contenedor MySQL mediante
Docker Compose:

```yaml
services:
  db:
    image: mysql:latest
    container_name: users-db
    restart: unless-stopped
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: ${MYSQL_DATABASE}
      MYSQL_USER: ${MYSQL_USER}
      MYSQL_PASSWORD: ${MYSQL_PASSWORD}
    ports:
      - "3307:3306"
    volumes:
      - ./.db:/var/lib/mysql
```

Para iniciar el contenedor desde la raíz del proyecto:

```bash
docker compose up -d
```

Para comprobar que el contenedor está activo:

```bash
docker ps
```

Para detener los servicios:

```bash
docker compose down
```

Docker publica MySQL en el puerto local `3307`. Las variables de `.env` deben coincidir con
las credenciales definidas en `docker-compose.yml`. Si se utiliza el usuario `mysql`,
configurar:

```env
DB_HOST=127.0.0.1
DB_USER=mysql
DB_PASS=admin
DB_NAME=user-ph
DB_PORT=3306
```

### 5.3. Variables de entorno

Crear un archivo `.env` en la raíz del proyecto a partir de las siguientes variables:

```env
DB_HOST=127.0.0.1
DB_USER=root
DB_PASS=tu_contraseña
DB_NAME=user-ph
DB_PORT=3307
TWITCH_CLIENT_ID=tu_client_id
TWITCH_CLIENT_SECRET=tu_client_secret
```

| Variable | Descripción | Obligatoria |
|---|---|---|
| `DB_HOST` | Dirección del servidor MySQL | Sí |
| `DB_USER` | Usuario de MySQL | Sí |
| `DB_PASS` | Contraseña del usuario MySQL | Sí |
| `DB_NAME` | Nombre de la base de datos, por ejemplo `user-ph` | Sí |
| `DB_PORT` | Puerto de MySQL, por ejemplo `3306` o `3307` | Sí |
| `TWITCH_CLIENT_ID` | Client ID de la aplicación de Twitch | Sí, para las rutas de Twitch |
| `TWITCH_CLIENT_SECRET` | Client Secret de la aplicación de Twitch | Sí, para las rutas de Twitch |

La base de datos debe contener las tablas `users`, `games`,`channels`, `user_games` y `users_channels`, descritas en la sección 6.4.

### 5.4. Ejecución del servicio con uvicorn

La aplicación FastAPI está en el archivo `main.py`, en la variable `app`. Uvicorn es el servidor
que la ejecuta, así que el comando se escribe como `archivo:variable`, es decir, `main:app`.

**Antes de iniciar:**
1. Verificar que el contenedor de MySQL esté activo (`docker ps`).
2. Verificar que el archivo `.env` exista en la raíz del proyecto (sección 5.3).
3. Tener el entorno virtual activado, o usar la ruta `venv/bin/uvicorn` como en los ejemplos.

**Iniciar el servicio** desde la raíz del proyecto:

```bash
# Activar el entorno virtual (macOS / Linux)
source venv/bin/activate

# Levantar el servicio con recarga automática al guardar cambios
uvicorn main:app --reload --port 5001
```

Si no quieres activar el entorno, ejecuta el mismo comando con la ruta completa:

```bash
venv/bin/uvicorn main:app --reload --port 5001
```

En Windows, la ruta del ejecutable es `venv\Scripts\uvicorn`:

```bash
venv\Scripts\uvicorn main:app --reload --port 5001
```

**Opciones principales:**

| Opción | Descripción |
|---|---|
| `main:app` | Archivo `main.py` y objeto `app` que contiene la aplicación. |
| `--reload` | Reinicia el servicio automáticamente al cambiar código. Úsalo solo en desarrollo. |
| `--port 5001` | Puerto de escucha. Se usa `5001` porque en macOS el puerto `5000` lo ocupa AirDrop (sección 8.2). |
| `--host 127.0.0.1` | Dirección de escucha. Es el valor por defecto; usa `0.0.0.0` solo si necesitas acceder desde otro equipo. |

**Verificar que el servicio funciona:**

- Página principal: `http://127.0.0.1:5001/`
- Documentación interactiva (Swagger): `http://127.0.0.1:5001/docs`
- Lista de usuarios: `http://127.0.0.1:5001/users`

Para detener el servicio, presiona `Ctrl + C` en la terminal donde se está ejecutando.

**Problemas comunes al iniciar:**

| Síntoma | Causa probable | Solución |
|---|---|---|
| `command not found: uvicorn` | El entorno virtual no está activo o no se instalaron las dependencias. | Activar `venv` y ejecutar la instalación de la sección 5.2. |
| `Address already in use` | Otro proceso usa el puerto. | Cambiar el puerto (por ejemplo `--port 5002`) o detener el proceso anterior. |
| `ModuleNotFoundError` | Se ejecuta desde una carpeta distinta a la raíz del proyecto. | Ejecutar el comando desde la carpeta que contiene `main.py`. |
| Error 500 en `/users` | MySQL no está activo o `.env` tiene credenciales incorrectas. | Revisar `docker ps` y los valores de `DB_*` en `.env`. |
| Error 500 en rutas de Twitch | Faltan `TWITCH_CLIENT_ID` o `TWITCH_CLIENT_SECRET`, o no hay conexión a internet. | Revisar `.env` (sección 5.3). |


---

## 6. Implementación y desarrollo

### 6.1. Funcionalidades implementadas

| ID | Funcionalidad | Descripción | Estado |
|---|---|---|---|


### 6.2. Descripción de los componentes principales




### 6.3. API y endpoints

| Método | Endpoint | Descripción | Parámetros |
|---|---|---|---|


**Reglas de negocio:**



### 6.5. Modelo de datos


| Tabla | Columna | Tipo sugerido | Restricción |
|---|---|---|---|



```mermaid
erDiagram


```


---

## 7. Pruebas y validación

### 7.1. Estrategia de pruebas


### 7.2. Registro de pruebas

| ID | Prueba | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|


---

## 8. Observaciones y decisiones técnicas

### 8.1. Observaciones generales



### 8.2. Decisiones técnicas

| Fecha | Decisión | Justificación | Impacto |
|---|---|---|---|


### 8.3. Problemas y limitaciones

Problemas resueltos en versiones anteriores:



### 8.4. Aspectos pendientes



---

## 9. Mejoras y trabajo futuro

| ID | Mejora propuesta | Prioridad | Complejidad | Estado |
|---|---|---|---|---|



### 9.1. Recomendaciones


---

## 10. Conclusiones

### 10.1. Resultados obtenidos



### 10.2. Valoración técnica



### 10.3. Dificultades encontradas





### 10.4. Conclusión final




---

## 11. Control de versiones y cambios

| Versión | Fecha | Autor | Descripción de los cambios |
|---|---|---|---|

---

## 12. Referencias y recursos

- [Documentación oficial de FastAPI](https://fastapi.tiangolo.com/)
- [Documentación oficial de Pydantic](https://docs.pydantic.dev/)
- [Documentación oficial de MySQL Connector/Python](https://dev.mysql.com/doc/connector-python/en/)
- [Documentación oficial de Docker Compose](https://docs.docker.com/compose/)
- [Documentación oficial de python-dotenv](https://saurabh-kumar.com/python-dotenv/)
- [Documentación oficial de OpenAPI](https://swagger.io/specification/)

---

## 13. Declaración de uso de herramientas de IA

Este proyecto se desarrolló con apoyo de un asistente de IA (Claude, de Anthropic), utilizado desde Claude Code en la terminal y en VS Code.

**Para qué se utilizó:**

- Redactar y actualizar esta documentación, incluidas las tablas de endpoints, el modelo de datos y los problemas conocidos.



**Límites de la verificación:**

- Las pruebas se hicieron con Postman, `curl` y con una base de datos simulada, no con una suite automatizada.


**Responsabilidad:** la autora es responsable del contenido, del comportamiento del código y de la documentación entregada.

---

**Última actualización:** 8 de diciembre 2026