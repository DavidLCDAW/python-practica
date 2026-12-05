from modelo.bbdd.Dbdestino import Dbdestino
from modelo.Destino import Destino


async def get_all() -> list[Destino]:
    return await Dbdestino.get_all()
