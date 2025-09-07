# Digital Mental Health Backend

## Run locally
bash
pip install -r requirements.txt
flask db upgrade
python wsgi.py

Run with Docker
docker-compose up --build

Endpoints

POST /api/v1/auth/register

POST /api/v1/moods/

POST /api/v1/chat/

GET /api/v1/resources/

GET /api/v1/admin/stats
