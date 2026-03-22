from anyio import wait_all_tasks_blocked
from fastapi import APIRouter, HTTPException, status, Depends
from pyasn1.codec.ber.decoder import stStop

from database import SessionDep
from models import WalletModel, UserModel
from schemas import WalletScheme
from routers.auth import get_current_user
from sqlalchemy import select, result_tuple

router = APIRouter(prefix='/wallet', tags=['wallet'])


@router.post('/BalanceChanges/')
async def ChangeBalance(balance_data: WalletScheme, session: SessionDep, check_user_id: UserModel = Depends(get_current_user)):
    stmt = select(WalletModel).where(WalletModel.wallet_user_id == check_user_id.user_id)
    result = await session.execute(stmt)
    wallet = result.scalar_one_or_none()

    new_balance = wallet.balance + balance_data.balance
    wallet.balance = new_balance
    try:
        await session.commit()
    except Exception:
        await session.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='Не удалось изменить баланс!')
    return {"message": "Баланс был изменен"}


@router.get('/CheckBalance')
async def CheckBalance(session: SessionDep, change_id: UserModel = Depends(get_current_user)):
    stmt = select(WalletModel.balance).where(WalletModel.wallet_user_id == change_id.user_id)
    result = await session.execute(stmt)
    balance = result.scalar()
    return {f'message': f'Ваш баланс : {balance}'}