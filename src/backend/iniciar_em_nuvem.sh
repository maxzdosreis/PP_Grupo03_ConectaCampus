#!/bin/sh
# Start do deploy em nuvem (INF-10, render.yaml). O plano gratuito do Render não tem
# pre-deploy nem terminal: migra e garante o primeiro Gestor a cada start (os dois são
# idempotentes) e só então sobe o servidor. Com uma instância só, não há corrida no
# migrate. O docker-compose.prod.yml não usa este script (lá migra o serviço "migrar").
set -e
python manage.py migrate --noinput
python manage.py garantir_gestor_inicial
exec ./servir.sh
