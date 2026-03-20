from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(description="Введите ваш username")
    password: str = Field(min_length=5, max_length=50, description="Придумайте и введите пароль от 5 до 50 символов")
    display_name: str = Field(description="Введите номер телефона")
    email: EmailStr = Field(description="Введите электронную почту")
    phone_number: str = Field(pattern=r'^\+7\d{10}$')

class UserLoginSchema(BaseModel):
    username: str
    password: str

class ChatAddScheme(BaseModel):
    chat_type: str
    title: str

class UserAuthScheme(BaseModel):
    email: EmailStr = Field(..., description='Электронная почта')
    password: str = Field(..., min_length=5, max_length=50, description='Пароль от 5 до 50 символов')

