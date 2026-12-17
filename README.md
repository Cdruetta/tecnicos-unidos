# TÉCNICOS UNIDOS – Etapa 2 (Infraestructura)

## Requisitos
- Ubuntu Server 24.04 LTS
- Docker Engine + Docker Compose v2
- Nginx del host (para producción)
- Dominio con DNS apuntando al servidor

## Puesta en marcha (desarrollo)

```bash
cp .env.example .env
# Editar .env: SECRET_KEY, contraseñas, dominios, STORAGE_ROOT
sudo mkdir -p /storage/tecnicos-unidos
sudo chown -R $USER:$USER /storage/tecnicos-unidos

docker compose up -d --build
docker compose ps
curl http://127.0.0.1:8000/health
