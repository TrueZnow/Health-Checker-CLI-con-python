import json
import httpx
import time
import asyncio

async def revisar_url(client, url):
    try:
        inicio = time.perf_counter()
        resultado = await client.get(url)
        duracion = time.perf_counter() - inicio

        print(f"{url} - {resultado.status_code} - {duracion:.2f} s")
        return {"url": url, "estado": resultado.status_code, "duracion": duracion}

    except httpx.RequestError as error:
        print(f"{url} - ERROR: {type(error).__name__}")
        return {"url": url, "estado": None, "error": type(error).__name__}

async def ver_urls():
    with open("url_grupo.json", "r") as file:
        url_grupo = json.load(file)
        urls = url_grupo["urls"]
    async with httpx.AsyncClient() as client:
        tareas = [revisar_url(client, url) for url in urls]
        inicio_total = time.perf_counter()
        reporte = await asyncio.gather(*tareas)
        duracion_total = time.perf_counter() - inicio_total
        print(f"Duracion total - {duracion_total:.2f} s")

        with open("REPORTE.json", "w") as file:
            json.dump(reporte, file, indent=4)

asyncio.run(ver_urls())