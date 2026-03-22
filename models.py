from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, func, text
from datetime import datetime
from typing import Annotated, List


create_at = Annotated[datetime, mapped_column(server_default=func.now())]


class Base(DeclarativeBase):
    pass


class UserModel(Base):
    __tablename__ =  'users'

    user_id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(20), unique=True)
    password : Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(unique=True)
    phone_number: Mapped[str] = mapped_column(String(12), unique=True)
    create_at: Mapped[create_at]

    is_admin: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)
    is_super_admin: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)
    wallets: Mapped[List["WalletModel"]] = relationship(back_populates="user")

class WalletModel(Base):
    __tablename__ = 'wallets'

    wallet_id: Mapped[int] = mapped_column(primary_key=True)
    balance: Mapped[int] = mapped_column(default=0)
    wallet_user_id: Mapped[int] = mapped_column(ForeignKey('users.user_id'))
    user: Mapped["UserModel"] = relationship(back_populates="wallets")