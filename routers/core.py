from database import SessionDep
from models import UserModel, WalletModel
from routers.auth import get_password_hash, authenticate_user, create_access_token, get_current_user
from schemas import UserSchema, UserAuthScheme
from fastapi import APIRouter, HTTPException, status, Response, Depends

router = APIRouter(prefix='/routers', tags=['core'])

@router.post("/Register/")
async def register_user(user_data: UserSchema, session: SessionDep) -> dict:
    try:
        users = UserModel(
            username=user_data.username,
            password=get_password_hash(user_data.password),
            email=user_data.email,
            phone_number=user_data.phone_number
        )
        session.add(users)
        await session.flush()

        wallet = WalletModel(
            wallet_user_id=users.user_id,
            balance=0
        )
        session.add(wallet)
        await session.commit()
    except Exception:
        await session.rollback()
        raise HTTPException(status_code =status.HTTP_409_CONFLICT, detail='Пользователь уже существует!')
    return {"message": "Вы успешно зарегистрированы!"}


@router.post("/Login/")
async def auth_user(response: Response, user_data: UserAuthScheme):
    try:
        check = await authenticate_user(email=user_data.email, password=user_data.password)
        if check is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Неверная почта или пароль')
        access_token = create_access_token({'sub': str(check.user_id)})
        response.set_cookie(key='users_access_token', value=access_token, httponly=True)
        return {'access_token': access_token, 'refresh_token': None}
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/GetMe/")
async def get_me(user_data: UserModel = Depends(get_current_user)):
    return user_data


@router.post("/Logout/")
async def logout_user(response: Response):
    response.delete_cookie(key='users_access_token')
    return {'message': 'Пользователь успешно вышел из системы!'}