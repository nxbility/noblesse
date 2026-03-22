from fastapi import FastAPI
from contextlib import asynccontextmanager
import routers.core, routers.admin, routers.wallet
import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    await routers.admin.create_tables()
    print("INFO:     База готова к работе")
    yield
    print("INFO:     Выключение")


app = FastAPI(lifespan=lifespan)
app.include_router(routers.core.router)
app.include_router(routers.admin.router)
app.include_router(routers.wallet.router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1")