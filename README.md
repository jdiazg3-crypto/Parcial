# Parcial - Backend Flask

Backend de usuarios y equipos de fútbol migrado a Flask con arquitectura por capas, persistencia SQLAlchemy, JWT y roles.

## Ejecutar

```bash
python -m venv .venv
pip install -r requirements.txt
flask --app app run --debug
```

La API queda en `/api/v1`; `GET /api/v1/health` verifica el servicio. Las rutas protegidas requieren `Authorization: Bearer <JWT>`.

No se publican credenciales reales. Para crear el administrador de prueba se debe usar una cuenta creada exclusivamente para la actividad.

