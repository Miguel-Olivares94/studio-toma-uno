# Studio Toma Uno

Página web en Django con planes, botón de WhatsApp y formulario que guarda clientes (admin en /admin).

## Correr local
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

## Railway
1. Sube esta carpeta a un repo de GitHub.
2. En Railway: New Project > Deploy from GitHub repo, y agrega una base PostgreSQL.
3. Variables: SECRET_KEY (texto largo al azar), DEBUG=0, WHATSAPP=56936903789. DATABASE_URL la pone Railway al conectar Postgres.
4. En la consola de Railway: python manage.py createsuperuser
