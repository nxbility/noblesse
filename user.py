from routers.dao.base import BaseDAO
from models import UserModel
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

class UserDAO(BaseDAO):
    BaseDAO.model = UserModel