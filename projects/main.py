from fastapi import FastAPI

import controlador.destino as ctr_destino
from modelo.Destino import Destino

app = FastAPI()


@app.get("/")
async def inicio():
    return {"mensaje": "Hola mundo"}


@app.get("/destinos", response_model=list[Destino])
async def destinos() -> list[Destino]:
    return await ctr_destino.get_all()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", reload=True, host="0.0.0.0", port=8000)
