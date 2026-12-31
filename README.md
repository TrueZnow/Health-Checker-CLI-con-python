# Health Checker de sitios web

Script de terminal en Python que revisa varias URL de forma concurrente, mide cuánto tarda cada una en responder y exporta un reporte en JSON.

## Características

- Lee las direcciones desde `url_grupo.json`.
- Hace las peticiones a la vez con `httpx.AsyncClient` y `asyncio.gather`.
- Muestra el código de estado y el tiempo de respuesta de cada sitio.
- Registra los fallos de las peticiones sin detener las demás.
- Muestra la duración total y guarda los resultados en `REPORTE.json`.

## Requisitos

- Python 3.8 o superior
- httpx

```bash
pip install httpx
```

## Configuración

Crea el archivo `url_grupo.json` en la carpeta del proyecto:

```json
{
    "urls": [
        "https://example.com",
        "https://github.com",
        "https://no-existe.invalid"
    ]
}
```

## Uso

```bash
python main.py
```

Ejemplo de salida (los tiempos y el orden pueden variar):

```text
https://no-existe.invalid - ERROR: ConnectError
https://example.com - 200 - 0.21 s
https://github.com - 200 - 0.35 s
Duracion total - 0.36 s
```

## Reporte

`REPORTE.json` contiene un elemento por cada URL, en el mismo orden del archivo de entrada. La duración se expresa en segundos (asegurar tener este archivo ya creado antes de correr el script).

```json
[
    {
        "url": "https://example.com",
        "estado": 200,
        "duracion": 0.2134
    },
    {
        "url": "https://no-existe.invalid",
        "estado": null,
        "error": "ConnectError"
    }
]
```

## Limitaciones conocidas

- No sigue redirecciones: muestra códigos como `301` o `302` tal como llegan.
- Usa el tiempo de espera por omisión de httpx (5 segundos por operación).
- Cada ejecución reemplaza el reporte anterior.
- Las rutas de los archivos dependen de la carpeta desde la que se ejecuta el script.
- Si `url_grupo.json` no existe o está mal escrito, el programa se detiene.
- Una URL con formato no válido también puede detener el programa.
- Los tiempos dependen de la red y una sola medición no basta para evaluar un sitio.

## Aprendizaje

Proyecto para practicar programación asíncrona, peticiones HTTP, manejo de errores y archivos JSON. Se desarrolló con orientación de una IA.
