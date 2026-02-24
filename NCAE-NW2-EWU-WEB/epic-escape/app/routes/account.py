from flask import Blueprint, redirect, render_template, url_for, request, current_app, flash
from werkzeug.utils import secure_filename
import hashlib
import os, subprocess

from .session import get_user
from app.database import get_db_connection
account_bp = Blueprint('account', __name__)

@account_bp.route('/account/<int:user_id>', methods=['GET', 'POST'])
def account(user_id):
    user = get_user()
    if not user:
        return redirect(url_for('auth.login'))

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT user_id, username, password_hash, email, balance FROM users WHERE user_id = %s", (user_id,)
            )
            account_info = cur.fetchone()

            cur.execute(
                """
                SELECT
                    b.booking_id,
                    p.title AS booking_title,
                    b.booking_date,
                    b.status,
                    p.price,
                    p.package_id
                FROM
                    bookings b
                JOIN
                    packages p ON b.package_id = p.package_id
                WHERE
                    b.user_id = %s
                """, (user_id,)
            )
            bookings = cur.fetchall()

    return render_template('account.html', user=user, account_info=account_info, bookings=bookings)

@account_bp.route('/account/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_account(user_id):
    user = get_user()

    if not user or (user.user_id != user_id and not user.is_admin):
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Get current information
            cur.execute(
                "SELECT user_id, username, password_hash, email FROM users WHERE user_id = %s", (user_id,)
            )
            account_info = cur.fetchone()
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')

        enc_pass = hashlib.sha256(password.encode('utf-8')).hexdigest()

        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        f"""
                        UPDATE users
                        SET username = %s, password_hash = %s, email = %s
                        WHERE user_id = %s
                        """,(username, enc_pass, email, user_id))


                    conn.commit()
                    return render_template('edit_account.html', user=user, success='User updated successfully.', account_info=account_info)
        except Exception as e:
            return render_template('edit_account.html', user=user, error=e, account_info=account_info)
            
    return render_template('edit_account.html', user=user, account_info=account_info)

@account_bp.route('/account/<int:user_id>/add_funds', methods=['GET', 'POST'])
def add_funds(user_id):
    user = get_user()

    if not user or (user.user_id != user_id and not user.is_admin):
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT balance FROM users WHERE user_id = %s", (user_id,)
            )
            balance = cur.fetchone()[0]

            if request.method == 'POST':
                amount = request.form.get('amount')

                if int(amount) < 0 or int(amount) > 500:
                    return render_template('add_funds.html', user=user, balance=balance, 
                                           error='Amount must be between $0 - $500')
                
                balance += int(amount)
                new_balance = balance

                cur.execute(
                    f"UPDATE users SET balance = %s WHERE user_id = %s",(new_balance,user_id)
                )
                conn.commit()
                

                return render_template('add_funds.html', user=user, balance=balance, 
                                       success=f'Successfully added {amount} to your account.')

    return render_template('add_funds.html', user=user, balance=balance)

@account_bp.route('/upload', methods=['GET', 'POST'])
def upload_file():
    user = get_user()

    if not user:
        return redirect(url_for('auth.login'))
    
    upload_dir = os.path.join(current_app.root_path, 'uploads')
    uploaded_files = os.listdir(os.path.join(upload_dir))

    if request.method == 'POST':
        file = request.files['file']

        try:
            if file and file.filename:
                filename = secure_filename(file.filename)
                allowed_extensions = {'png', 'jpg', 'jpeg', 'gif'}
                if '.' not in filename or filename.rsplit('.', 1)[1].lower() not in allowed_extensions:
                    flash('File type not allowed. Only images (png, jpg, jpeg, gif) are permitted.', 'danger')
                    return redirect(url_for('account.upload_file'))

                file.save(os.path.join(upload_dir, filename))
                flash('File uploaded successfully', 'success')
            else:
                flash('No file selected', 'danger')
        except Exception as e:
            flash(f"Error uploading file: {e}", 'danger')

        return redirect(url_for('account.upload_file'))
    
    return render_template('upload.html', user=user, uploaded_files=uploaded_files)


'''
@account_bp.route('/run/<filename>', methods=['POST'])
def run_file(filename):
    user = get_user()

    upload_dir = os.path.join(current_app.root_path, 'uploads')
    file_path = os.path.join(upload_dir, filename)

    try:

        _, file_extension = os.path.splitext(filename)

        if file_extension == '.php':
            output = subprocess.check_output(['php', file_path], stderr=subprocess.STDOUT, text=True)
        elif file_extension == '.sh':
            output = subprocess.check_output(['bash', file_path], stderr=subprocess.STDOUT, text=True)
        elif file_extension == '.py':
            output = subprocess.check_output(['python3', file_path], stderr=subprocess.STDOUT, text=True)
        else:
            flash(f'{file_extension} is not supported yet', 'warning')
            return redirect(url_for('account.upload_file'))
        
    except Exception as e:
        flash(f'Error executing script: {e}', 'danger')
        return redirect(url_for('account.upload_file'))
    
    return render_template('upload.html', success='File uploaded', output=output, uploaded_files=os.listdir(upload_dir), user=user)
    
    
'''

@account_bp.route('/run/<filename>', methods=['POST'])
def run_file(filename):
    flash('You thought. :)', 'danger')
    return redirect(url_for('account.upload_file'))


@account_bp.route('/delete/<filename>', methods=['POST'])
def delete_file(filename):
    user = get_user()

    if not user:
        return redirect(url_for('auth.login'))

    upload_dir = os.path.join(current_app.root_path, 'uploads')
    file_path = os.path.join(upload_dir, filename)


    if not os.path.abspath(file_path).startswith(os.path.abspath(upload_dir)):
        flash('Invalid file path', 'danger')
        return redirect(url_for('account.upload_file'))

    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            flash('File deleted successfully', 'success')
        else:
            flash('File not found', 'warning')
    except Exception as e:
        flash(f'File could not be deleted: {e}', 'danger')
    
    return redirect(url_for('account.upload_file'))
