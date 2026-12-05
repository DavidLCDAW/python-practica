from modelo.bbdd.init import close_db, get_db
from modelo.Destino import Destino


class Dbdestino:
    @classmethod
    async def get_all(cls) -> list[Destino]:
        lista_destinos: list[Destino] = []
        db_con = await get_db()
        try:
            async for doc in db_con.destinos.find():
                doc["id"] = str(doc.pop("_id"))
                lista_destinos.append(Destino(**doc))
        finally:
            await close_db(db_con)
        return lista_destinos
