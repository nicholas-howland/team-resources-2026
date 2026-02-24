from flask import request, Blueprint, redirect, render_template, url_for, make_response, session
import hashlib
from app.jwt_utils import create_jwt_token, delete_token, is_valid, decode_jwt_token, is_user_authenticated

#from .session import get_user
from app.database import get_db_connection

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
   
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        enc_password = hashlib.sha256(password.encode('utf-8')).hexdigest()

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT user_id, role FROM users WHERE username = %s AND password_hash = %s",
                    (username, enc_password)
                )
                User = cur.fetchone()

        
        if User:
            user_id, role = User[0], User[1]

            token = create_jwt_token(user_id)
                        
            if token:
                next_url = session.pop('next', None)
                if next_url:
                    response = make_response(redirect(next_url))
                elif role == 'admin':
                    response = make_response(redirect(url_for('admin.dashboard')))
                else:              
                    response = make_response(redirect(url_for('account.account', user_id=user_id)))
                response.set_cookie(
                    'token',
                    token,
                    httponly=True,
                    samesite='Lax',
                    secure=False
                    )

                return response
            
        return render_template('login.html', error='Incorrect username or password')
    
    return render_template('login.html')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')

        enc_password = hashlib.sha256(password.encode('utf-8')).hexdigest()

        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT COUNT(*) FROM users WHERE username = %s", (username,))
                    count = cur.fetchone()[0]

                    if count:
                        return render_template('register.html', error=f'"{username}" already exists')
                    
                    cur.execute(
                        "INSERT INTO users (username, password_hash, email, role) VALUES (%s, %s, %s, 'user')",
                        (username, enc_password, email)
                    )
                    conn.commit()

                    return render_template('register.html', success='User added successfully')
        except Exception as e:
            return render_template('register.html', error=e)

    return render_template('register.html')
    
@auth_bp.route('/logout', methods=['GET', 'POST'])
def logout():
    jwt_token = request.cookies.get('token')
    if jwt_token:
        delete_token(jwt_token)
        response = redirect(url_for('auth.login'))
        response.delete_cookie('token')
        return response
    
@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        return render_template('forgot-password.html', success='Then you should have better memory :)')

    return render_template('forgot-password.html')
