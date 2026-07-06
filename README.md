Este es un proyecto de [Next.js](https://nextjs.org) generado con [`create-next-app`](https://nextjs.org/docs/pages/api-reference/create-next-app), que combina un frontend en React/Next.js con una función serverless en Python (FastAPI) que genera ideas de negocio con IA usando [OpenRouter](https://openrouter.ai).

## Requisitos previos

- [Node.js](https://nodejs.org) 18 o superior
- [Python](https://www.python.org) 3.9 o superior y `pip`
- Una cuenta de [Vercel](https://vercel.com) (para desplegar o para correr el proyecto localmente con `vercel dev`)
- Una API key de [OpenRouter](https://openrouter.ai/keys)

## Instalación

1. Clona el repositorio e instala las dependencias de Node:

```bash
npm install
```

2. Instala las dependencias de Python usadas por la función serverless en `api/index.py`:

```bash
pip install -r requirements.txt
```

3. Crea un archivo `.env` en la raíz del proyecto con tu API key de OpenRouter:

```bash
OPENROUTER_API_KEY=tu_api_key_aqui
```

## Ejecutar el proyecto localmente

Este proyecto tiene dos partes: las páginas de Next.js (`pages/`) y una función serverless en Python (`api/index.py`) que Vercel expone en la ruta `/api`. Para levantar ambas partes juntas localmente, usa la CLI de Vercel en lugar de `next dev`:

```bash
npm install -g vercel
vercel dev
```

Esto simula el entorno de Vercel en tu máquina, incluyendo la ejecución de la función Python y la carga de las variables de entorno definidas en `.env`.

Abre [http://localhost:3000](http://localhost:3000) en tu navegador para ver el resultado. La página consume el endpoint `/api`, que devuelve un stream (Server-Sent Events) con una idea de negocio generada por IA.

> Nota: si solo necesitas trabajar en el frontend y no en la función Python, puedes usar `npm run dev`, pero el endpoint `/api` no funcionará porque `next dev` no ejecuta funciones serverless en Python.

## Estructura del proyecto

- `pages/index.tsx` — página principal que consume el endpoint `/api` y renderiza la idea de negocio en Markdown.
- `api/index.py` — función serverless en Python (FastAPI) que llama a la API de OpenRouter y transmite la respuesta como Server-Sent Events.
- `requirements.txt` — dependencias de Python necesarias para la función serverless.

## Despliegue en Vercel

El proyecto ya está configurado para desplegarse en [Vercel](https://vercel.com), que detecta automáticamente tanto el proyecto de Next.js como la función Python dentro de `api/`.

1. Sube el repositorio a GitHub, GitLab o Bitbucket (o usa la CLI de Vercel directamente).
2. Importa el proyecto en [Vercel](https://vercel.com/new).
3. En la configuración del proyecto, agrega la variable de entorno `OPENROUTER_API_KEY` con tu API key de OpenRouter (Project Settings → Environment Variables).
4. Despliega. Vercel instalará automáticamente las dependencias de `package.json` y `requirements.txt`.

También puedes desplegar desde tu terminal con:

```bash
vercel
```

## Más información

Para aprender más sobre Next.js, revisa los siguientes recursos:

- [Documentación de Next.js](https://nextjs.org/docs) — funciones y API de Next.js.
- [Aprende Next.js](https://nextjs.org/learn-pages-router) — tutorial interactivo de Next.js.
- [Repositorio de Next.js en GitHub](https://github.com/vercel/next.js) — tus comentarios y contribuciones son bienvenidos.

Para más detalles sobre el despliegue, consulta la [documentación de despliegue de Next.js](https://nextjs.org/docs/pages/building-your-application/deploying).
