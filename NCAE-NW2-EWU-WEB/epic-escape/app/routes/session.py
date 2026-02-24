from app.jwt_utils import decode_jwt_token, is_valid
from typing import Union
from flask import request

from app.database import get_db_connection

# Import secret key
#SECRET_KEY = current_app.config['JWT_SECRET_KEY']

class User:
    def __init__(self, user_id: str, username: Union[str, None], role: Union[str, None]):
        self.__user_id = user_id
        self.__username = username
        self.__role = role

    @property
    def user_id(self) -> int:
        return self.__user_id
    
    @property
    def username(self) -> Union[str, None]:
        return self.__username

    @property
    def role(self) -> Union[str, None]:
        return self.__role
    
    @property
    def is_admin(self) -> bool:
        return self.__role == 'admin'  

def get_user() -> Union[User, None]:
    token = request.cookies.get("token", None)

    if token is None or not is_valid(token):
        return None
    
    user_id = decode_jwt_token(token)
    if user_id is None:
        return None
        
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT user_id, username, role FROM users WHERE user_id = %s", (user_id,)
            )
            result = cur.fetchone()

            if result is None:
                return None
            
            user_id, username, role = result
            return User(user_id, username, role)
