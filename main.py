from fastapi import FastAPI
import database
from routers import api_router


app = FastAPI()


@app.on_event("startup")
async def on_startup():
    async with database.engine.begin() as conn:
        await conn.run_sync(database.Base.metadata.create_all)

app.include_router(api_router)
