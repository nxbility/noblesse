from pydantic import BaseModel, EmailStr, Field


class UserSchema(BaseModel):
    username: str = Field(description="Введите ваш username")
    password: str = Field(min_length=5, max_length=50, description="Придумайте и введите пароль от 5 до 50 символов")
    email: EmailStr = Field(description="Введите электронную почту")
    phone_number: str = Field(pattern=r'^\+7\d{10}$')

class UserAuthScheme(BaseModel):
    email: EmailStr = Field(..., description='Электронная почта')
    password: str = Field(..., min_length=5, max_length=50, description='Пароль от 5 до 50 символов')

class WalletScheme(BaseModel):
    balance: int

