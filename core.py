from database import async_engine, SessionDep
from models import Base, UserModel
from routers.auth import get_password_hash, authenticate_user, create_access_token, get_current_user, \
    get_current_admin_user
from schemas import UserBase, UserAuthScheme
from fastapi import APIRouter, HTTPException, status, Response, Depends
from routers.dao.user import UserDAO


router = APIRouter(prefix='/routers', tags=['core'])


@router.post("/CreateTables")
async def create_tables():
    async_engine.echo = False
    async with async_engine.begin() as conn:
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    return {'ok': True}


@router.post("/register")
async def register_user(user_data: UserBase, session: SessionDep) -> dict:
    users = UserModel(
        username=user_data.username,
        password=get_password_hash(user_data.password),
        display_name=user_data.display_name,
        email=user_data.email,
        phone_number=user_data.phone_number
    )
    session.add(users)
    try:
        await session.commit()
    except Exception:
        await session.rollback()
        raise HTTPException(status_code =status.HTTP_409_CONFLICT, detail='Пользователь уже существует!')
    return {"message": "Вы успешно зарегистрированы!"}


@router.post("/login")
async def auth_user(response: Response, user_data: UserAuthScheme):
    check = await authenticate_user(email=user_data.email, password=user_data.password)
    if check is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Неверная почта или пароль')
    access_token = create_access_token({'sub': str(check.user_id)})
    response.set_cookie(key='users_access_token', value=access_token, httponly=True)
    return {'access_token': access_token, 'refresh_token': None}


@router.get("/me/")
async def get_me(user_data: UserModel = Depends(get_current_user)):
    return user_data


@router.post("/logout/")
async def logout_user(response: Response):
    response.delete_cookie(key='users_access_token')
    return {'message': 'Пользователь успешно вышел из системы!'}


@router.get("/SelectUsers")
async def get_all_users(user_data : UserModel = Depends(get_current_admin_user)):
    return await UserDAO.find_all()
