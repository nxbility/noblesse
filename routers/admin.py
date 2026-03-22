from fastapi import APIRouter, Depends
from database import async_engine
from models import Base, UserModel
from routers.auth import get_current_admin_user
from dao.user import UserDAO

router = APIRouter(prefix='/admin', tags=['admin'])

@router.post("/CreateTables/")
async def create_tables(user_data : UserModel = Depends(get_current_admin_user)):
    async_engine.echo = False
    async with async_engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {'ok': True}

@router.get("/SelectUsers/")
async def get_all_users(user_data : UserModel = Depends(get_current_admin_user)):
    return await UserDAO.find_all()