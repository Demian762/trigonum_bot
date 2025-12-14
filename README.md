# Trigonum Bot

Bot de chat para Twitch desarrollado con **TwitchIO 2.9**, diseñado para el canal de Trigonum Astrología.

## Ambiente Virtual e Instalación

Crear ambiente virtual:
```powershell
python -m venv venv
```

Activar ambiente virtual:
```powershell
venv\Scripts\activate
```

Instalar dependencias:
```powershell
pip install -r requirements.txt
```

### Compilar a Ejecutable (.exe) con PyInstaller

Para crear un archivo ejecutable completamente independiente con todas las credenciales incluidas:

```powershell
pyinstaller --onefile --name "TrigonumBot" bot.py
```

Opciones utilizadas:
- `--onefile`: Crea un único archivo .exe ejecutable
- `--name "TrigonumBot"`: Nombre del ejecutable

El archivo ejecutable se creará en la carpeta `dist/` como `TrigonumBot.exe`

**Ventaja:** El ejecutable incluye todas las credenciales configuradas en `secretos.py`, así que no requiere archivos externos ni variables de entorno adicionales.

## Comandos Disponibles

| Comando | Alias | Descripción |
|---------|-------|-------------|
| `!hola` | — | Saluda al usuario |
| `!nosotras` | `!somos`, `!trigonum` | Información sobre Trigonum Astrología |
| `!instagram` | `!ig` | Link de Instagram |
