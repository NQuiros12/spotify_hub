# Spotify Hub

Proyecto CLI que busca canciones en Spotify y obtiene el enlace de la versión musical en YouTube Music.

## Requisitos
- Python 3.10+
- Git (opcional)
- Credenciales de Spotify (Client ID y Client Secret)

## Instalación (Windows)
1. Clona el repositorio o descarga los archivos.
2. Desde la raíz del proyecto crea y activa un entorno virtual:

```powershell
py -3 -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
. .venv\Scripts\Activate.ps1
```

3. Actualiza `pip` e instala dependencias:

```powershell
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements.txt
```

## Configuración de credenciales
Crea un archivo `.env` en la raíz con tus credenciales de Spotify:

```
SPOTIFY_CLIENT=tu_spotify_client_id
SPOTIFY_SECRET=tu_spotify_client_secret
# Opcional si usas la YouTube Data API:
# YOUTUBE_API_KEY=tu_api_key
```

El proyecto utiliza `python-dotenv` para cargar estas variables automáticamente.

## Uso
El punto de entrada es `main.py` (Typer CLI). Ejemplos:

```powershell
# Buscar por nombre de canción
python main.py name "Never Gonna Give You Up"

# Buscar a partir de una URL de Spotify
python main.py url "https://open.spotify.com/track/<id>"
```

La salida mostrará el enlace de Spotify y el enlace de YouTube Music (si se encuentra).

## Notas y troubleshooting
- `ytmusicapi` puede requerir configuración adicional (headers o login) para búsquedas más fiables; si tienes problemas, puedes usar la YouTube Data API con `YOUTUBE_API_KEY` y adaptar `services/youtube/youtube_wrapper.py`.
- Si obtienes errores de autenticación con Spotify, revisa que `SPOTIFY_CLIENT` y `SPOTIFY_SECRET` sean correctos.
- Si usas Windows y aparece un error al activar el script, ejecuta `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` antes de activar el entorno.

## Desarrollo
- Estructura principal:
  - `main.py` — CLI
  - `services/spotify/spotify_wrapper.py` — interacción con la API de Spotify
  - `services/youtube/youtube_wrapper.py` — búsqueda en YouTube / YouTube Music
  - `services/request/request_handler.py` — orquestador de búsquedas
  - `objects/responses.py` — modelos de respuesta