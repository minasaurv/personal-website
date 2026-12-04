FROM node:22-slim AS tailwind

WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY tailwind ./tailwind
COPY templates ./templates
COPY static/js ./static/js
COPY scripts ./scripts
RUN npm run tailwind:build \
    && npm run fontawesome:copy

FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN apt-get update \
    && apt-get install --yes --no-install-recommends libpq5 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
COPY --from=tailwind /app/static/css/site.css ./static/css/site.css
COPY --from=tailwind /app/static/vendor/fontawesome ./static/vendor/fontawesome

# collectstatic never connects to the database; the placeholder only satisfies settings validation.
RUN mkdir -p /app/media /app/staticfiles \
    && DATABASE_URL=postgresql://build:build@localhost:5432/build python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --timeout 120"]
