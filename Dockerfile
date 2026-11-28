FROM python:3.14-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN python manage.py collectstatic --noinput

# Render sets PORT, 8000 is the default elsewhere
CMD python manage.py migrate && gunicorn config.wsgi --bind 0.0.0.0:${PORT:-8000}
