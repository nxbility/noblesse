from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, ForeignKey, func, DateTime, Boolean, text
from datetime import datetime
from typing import Annotated

intpk = Annotated[int, mapped_column(primary_key=True)]
last_seen_at = Annotated[datetime, mapped_column(server_default=func.now(), onupdate=datetime.now())]
create_at = Annotated[datetime, mapped_column(server_default=func.now())]


class Base(DeclarativeBase):
    pass

class UserModel(Base):
    __tablename__ =  'users'

    user_id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(20), unique=True)
    password : Mapped[str] = mapped_column(String(255))
    display_name: Mapped[str] = mapped_column(String(25))
    email: Mapped[str] = mapped_column(unique=True)
    phone_number: Mapped[str] = mapped_column(String(12), unique=True)
    is_online: Mapped[bool] = mapped_column(Boolean, default=True)
    last_seen_at: Mapped[last_seen_at]
    create_at: Mapped[create_at]

    is_user: Mapped[bool] = mapped_column(default=True, server_default=text('true'), nullable=False)
    is_student: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)
    is_teacher: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)
    is_admin: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)
    is_super_admin: Mapped[bool] = mapped_column(default=False, server_default=text('false'), nullable=False)

    extend_existing = True

class ChatModel(Base):
    __tablename__ = 'chats'

    chat_id: Mapped[intpk]
    chat_type: Mapped[str] = mapped_column(String(10))
    title: Mapped[str] = mapped_column(String(255), unique=True)
    created_by: Mapped[int] = mapped_column(ForeignKey('users.user_id', ondelete="CASCADE"))
    create_at: Mapped[create_at]


class ChatParticipantModel(Base):
    __tablename__ = 'chat_participants'

    chat_id: Mapped[int] = mapped_column(ForeignKey('chats.chat_id'), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.user_id', ondelete="CASCADE"))
    role: Mapped[str] = mapped_column(String(20))
    joined_at: Mapped[create_at]


class MessageModel(Base):
    __tablename__ = 'messages'

    message_id : Mapped[intpk]
    chat_id: Mapped[int] = mapped_column(ForeignKey('chats.chat_id'))
    sender_id: Mapped[int] = mapped_column(ForeignKey('users.user_id'))
    content: Mapped[str] = mapped_column(String(510))
    create_at: Mapped[create_at]
    updated_at: Mapped[last_seen_at]


class MessageStatusModel(Base):
    __tablename__ = 'messages_status'

    message_id: Mapped[int] = mapped_column(ForeignKey('messages.message_id'), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.user_id'), primary_key=True)
    status: Mapped[str] = mapped_column(String(20))
    updated_at: Mapped[last_seen_at]