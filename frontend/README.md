# Técnicos Unidos — Frontend

Vue 3 + Vite + PrimeVue. Consume la API en `/api/v1`.

## Desarrollo

```bash
npm install
cp .env.example .env
npm run dev
```

El backend debe estar escuchando en `http://localhost:8000`. Vite reenvía
`/api/*` hacia ese destino; para apuntar a otro host usar
`VITE_API_PROXY_TARGET` (por ejemplo `http://127.0.0.1:8000`).

```bash
npm run build     # genera dist/
npm run preview   # sirve dist/ con el mismo proxy /api
```

## Deploy en Vercel

1. Subir el repositorio a GitHub/GitLab/Bitbucket e importarlo en Vercel.
2. Configurar **Root Directory** = `frontend` (si el repo es el proyecto
   completo). Vercel detecta Vite automáticamente:
   - Build Command: `npm run build`
   - Output Directory: `dist`
3. Variable de entorno del proyecto: `VITE_API_URL=/api/v1`.
4. `vercel.json` reenvía `/api/v1/*` al backend
   (`https://api-tecnicos-unidos.duckdns.org`). Si cambiás el dominio del
   backend, actualizá ese `destination`.
5. Deploy.

Ese reenvío hace que el navegador hable siempre con el mismo origen: no hace
 falta tocar CORS ni las cookies de refresh (que usan `SameSite=Strict`).

> No usar una URL absoluta en `VITE_API_URL`: obligaría a configurar CORS y
> cookies cross-site en el backend.

## PWA

La app es instalable: `public/manifest.webmanifest` + íconos PNG y un service
worker (`public/sw.js`) registrado sólo en producción. El service worker guarda
el app shell para abrir la interfaz offline, pero **nunca cachea `/api`**: las
llamadas al backend siempre van a la red (necesitás conexión para login,
descargas y datos).

Si cambiás el contenido del shell y querés invalidar la caché, subí la versión
de `CACHE` en `public/sw.js`.

## Estructura

```
src/
  assets/styles/   estilos globales y variables de tema
  components/      componentes reutilizables
  layouts/         default / auth / admin
  router/          rutas y guards
  services/        clientes axios por dominio
  stores/          Pinia
  utils/           formateo y manejo de errores
  views/           pantallas
```
