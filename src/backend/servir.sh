#!/bin/sh
# Servidor de produção (INF-08). PORT vem do provedor de nuvem (o Render injeta,
# INF-10); sem ela, 8000, a porta do docker-compose.prod.yml. O exec mantém o gunicorn
# como PID 1.
exec gunicorn config.wsgi:application \
    --bind "0.0.0.0:${PORT:-8000}" \
    --workers "${GUNICORN_WORKERS:-3}" \
    --timeout "${GUNICORN_TIMEOUT:-30}" \
    --access-logfile -
