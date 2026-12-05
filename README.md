# Parcial - Backend Flask

Backend de usuarios y equipos de fútbol migrado a Flask con arquitectura por capas, persistencia SQLAlchemy, JWT y roles.

## Ejecutar

```bash
python -m venv .venv
pip install -r requirements.txt
flask --app app run --debug
```

Para crear el administrador de prueba de forma segura:

```bash
ADMIN_EMAIL=admin@example.com ADMIN_PASSWORD='cambia-esta-clave' python seed_admin.py
```

En Render configura `DATABASE_URL` con una base PostgreSQL y `JWT_SECRET_KEY` con un valor aleatorio largo. No subas un archivo `.env` ni credenciales al repositorio.

La API queda en `/api/v1`; `GET /api/v1/health` verifica el servicio. Las rutas protegidas requieren `Authorization: Bearer <JWT>`.

No se publican credenciales reales. Para crear el administrador de prueba se debe usar una cuenta creada exclusivamente para la actividad.

