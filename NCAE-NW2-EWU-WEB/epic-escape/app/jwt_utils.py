from .database import get_db_connection
from flask_jwt_extended import create_access_token, decode_token
from datetime import datetime, timedelta, timezone
from flask import request
import jwt

def create_jwt_token(user_id):
    token = create_access_token(identity=str(user_id), expires_delta=timedelta(hours=6))
    expires_at = datetime.now(timezone.utc) + timedelta(hours=5)
    #expires_at = datetime.now() + timedelta(hours=24)
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            try:
                cur.execute(
                    """
                    INSERT INTO sessions (user_id, jwt_token, expires_at)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (jwt_token) DO UPDATE
                    SET user_id = EXCLUDED.user_id,
                        expires_at = EXCLUDED.expires_at
                    """, (user_id, token, expires_at)
                )
                conn.commit()

                return token
            except Exception as e:
                print(f"An error occurred: {e}")
                raise  # Re-raise for more context

def is_valid(jwt_token):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            try:
                cur.execute(
                    "SELECT jwt_token FROM sessions WHERE jwt_token = %s AND expires_at > NOW()",
                    (jwt_token,)
                )
                result = cur.fetchone()
                return result is not None

            except Exception as e:
                print(f"An error occurred: {e}")
                return False
            
def decode_jwt_token(token):
    try:
        decoded_token = decode_token(token, allow_expired=True)
        return decoded_token.get('sub')
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
    
def is_user_authenticated():
    token = request.cookies.get('token')
    if token:
        try:
            decoded_token = decode_jwt_token(token)
            return decoded_token is not None
        except jwt.ExpiredSignatureError:
            return False
        except jwt.InvalidTokenError:
            return False
    return False
            
def delete_token(jwt_token):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            try:
                cur.execute(
                    "DELETE FROM sessions WHERE jwt_token = %s", (jwt_token)
                )
                conn.commit()
                cur.close()
                conn.close()

                return "Token revoked"
            except Exception as e:
                print(f"An error occurred: {e}")
                return None
