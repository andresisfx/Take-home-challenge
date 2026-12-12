#!/bin/bash

docker compose up --build -d --force-recreate
docker compose exec app alembic upgrade head