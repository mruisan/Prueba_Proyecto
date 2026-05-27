@echo off
echo Iniciando MongoDB con Docker Compose...
docker compose up -d
echo MongoDB iniciado en mongodb://localhost:27017/
pause
