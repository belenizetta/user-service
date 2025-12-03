# user-service

Este microservicio implementa un CRUD completo de la entidad User usando FastAPI, SQLAlchemy y PostgreSQL. Incluye contenedores, migraciones Alembic, tests con Pytest, formato/estilo con Black y Ruff y documentación OpenAPI exportada en `openapi.json`.

## Stack y decisiones

- Lenguaje: Python 3.12+
- Framework: FastAPI
- Dependencias: `requirements.txt` (elegido por simplicidad en contenedores y CI; evita instalar Poetry dentro del contenedor y permite `pip install -r requirements.txt` directo)
- Base de datos: PostgreSQL
- ORM: SQLAlchemy 2.x
- Migraciones: Alembic
- Testing: Pytest
- Formato/Análisis: Black, Ruff
- Contenedores: Dockerfile + docker-compose
- Logs: JSON estructurado usando `logging`

## Estructura

```
/src
  /app
    main.py
    config.py
    /api
      __init__.py
      router.py
    /models
      __init__.py
      models.py
    /schemas
      __init__.py
      requests.py
      responses.py
    /services
      __init__.py
      service.py
    /db
      __init__.py
      session.py
/tests
  test_endpoints.py
  test_service.py
alembic.ini
/migrations
  env.py
  /versions
    20251203_000001_initial.py
Dockerfile
docker-compose.yml
requirements.txt
openapi.json
README.md
```

## Configuración

Variables de entorno principales:

- `POSTGRES_HOST` (por defecto `db`)
- `POSTGRES_PORT` (por defecto `5432`)
- `POSTGRES_DB` (por defecto `user_service`)
- `POSTGRES_USER` (por defecto `postgres`)
- `POSTGRES_PASSWORD` (por defecto `postgres`)
- `SERVICE_NAME` (por defecto `user-service`)
- `DATABASE_URL` opcional (si se define, se usa directamente, formato `postgresql+psycopg://user:pwd@host:port/db`)

## Levantar el servicio

- Requisitos: Docker y Docker Compose.
- Comando:

```
docker compose up --build
```

- Acceso:
  - API: `http://localhost:8000`
  - Documentación: `http://localhost:8000/docs`

## Migraciones Alembic

Dentro del contenedor o local con dependencias instaladas:

```
alembic upgrade head
```

## Correr tests

Instalar dependencias localmente y ejecutar Pytest:

```
pip install -r requirements.txt
pytest -q
```

## Formato y análisis

```
black .
ruff check .
```

## Construir imagen

```
docker build -t user-service:latest .
```

## Interactuar con la API

- Crear usuario:

```
POST /users
{
  "name": "Alice",
  "email": "alice@example.com",
  "password": "secret"
}
```

- Listar usuarios:

```
GET /users
```

- Obtener usuario:

```
GET /users/{id}
```

- Actualizar usuario:

```
PUT /users/{id}
{
  "name": "Alice Smith"
}
```

- Eliminar usuario:

```
DELETE /users/{id}
```

## Reemplazo de parámetros dinámicos

- Nombre del microservicio: `user-service`
- Entidad principal: `User`
- Campos: `name:str`, `email:str`, `password:str`

Para otro microservicio, reemplazar nombre del proyecto, nombres de clase/esquemas/rutas y migraciones según la nueva entidad y campos.

