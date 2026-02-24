from flask import Blueprint, request, url_for, redirect, render_template
import hashlib, subprocess

from app.database import get_db_connection
from .session import get_user

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin')
def dashboard():
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    # Pagination handling
    items_per_page = 5

    user_page = request.args.get('user_page', 1, type=int)
    dest_page = request.args.get('dest_page', 1, type=int)
    pack_page = request.args.get('pack_page', 1, type=int)
    book_page = request.args.get('book_page', 1, type=int)

    # Calculate start index for pagination
    user_offset = (user_page - 1) * items_per_page
    dest_offset = (dest_page - 1) * items_per_page
    pack_offset = (pack_page - 1) * items_per_page
    book_offset = (book_page - 1) * items_per_page
        
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Fetch Users
            cur.execute("SELECT COUNT(*) FROM users")
            total_users = cur.fetchone()[0]
            cur.execute(
                """
                SELECT user_id, username, password_hash, role, balance
                FROM users ORDER BY user_id ASC
                LIMIT %s OFFSET %s
                """, (items_per_page, user_offset)
            )
            users_info = cur.fetchall()

            # Fetch Destinations
            cur.execute("SELECT COUNT(*) FROM destinations")
            total_destinations = cur.fetchone()[0]
            cur.execute(
                """
                SELECT dest_id, name, description 
                FROM DESTINATIONS ORDER BY dest_id ASC
                LIMIT %s OFFSET %s
                """, (items_per_page, dest_offset)
            )
            destinations = cur.fetchall()

            # Fetch Packages
            cur.execute("SELECT COUNT(*) FROM packages")
            total_packages = cur.fetchone()[0]
            cur.execute(
                """
                SELECT package_id, title, price 
                FROM packages ORDER BY package_id ASC
                LIMIT %s OFFSET %s
                """, (items_per_page, pack_offset)
            )
            packages = cur.fetchall()
            
            # Fetch Bookings with username and package title
            cur.execute("SELECT COUNT(*) FROM bookings")
            total_bookings = cur.fetchone()[0]
            cur.execute(
                """
                SELECT b.booking_id, u.username, p.title, b.status
                FROM bookings b
                JOIN users u ON b.user_id = u.user_id
                JOIN packages p ON b.package_id = p.package_id
                ORDER BY b.booking_id ASC
                LIMIT %s OFFSET %s
                """, (items_per_page, book_offset)
            )
            bookings = cur.fetchall()

            total_user_pages = (total_users + items_per_page - 1) // items_per_page
            total_dest_pages = (total_destinations + items_per_page - 1) // items_per_page
            total_pack_pages = (total_packages + items_per_page - 1) // items_per_page
            total_book_pages = (total_bookings + items_per_page - 1) // items_per_page

    return render_template('admin.html', 
                           user=user,
                           users_info=users_info, total_user_pages=total_user_pages, user_page=user_page,
                           destinations=destinations, total_dest_pages=total_dest_pages, dest_page=dest_page,
                           packages=packages, total_pack_pages=total_pack_pages, pack_page=pack_page,
                           bookings=bookings, total_book_pages=total_book_pages, book_page=book_page
                           )

@admin_bp.route('/admin/add_user', methods=['GET', 'POST'])
def add_user():
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        enc_pass = hashlib.sha256(password.encode('utf-8')).hexdigest()
        email = request.form.get('email')
        role = request.form.get('role')

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                try:
                    cur.execute(
                        "INSERT INTO users (username, password_hash, email, role) VALUES (%s, %s, %s, %s)",
                        (username, enc_pass, email, role)
                    )
                    conn.commit()

                    return render_template('/admin/add_user.html', user=user, success='User added successfully')

                except Exception as e:
                    return render_template('/admin/add_user.html', user=user, error=e)

    return render_template('/admin/add_user.html', user=user)


@admin_bp.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT user_id, username, password_hash, role, balance FROM users WHERE user_id = %s", (user_id,)
            )
            user_data = cur.fetchone()

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        balance = request.form.get('balance')

        if password == user_data[2]:
            enc_pass = password
        else:
            enc_pass = hashlib.sha256(password.encode('utf-8')).hexdigest()
        
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                try:
                    cur.execute(
                        """
                        UPDATE users
                        SET username = %s, password_hash = %s, role = %s, balance = %s
                        WHERE user_id = %s
                        """, (username, enc_pass, role, balance, user_id)
                    )
                    conn.commit()
                    return redirect(url_for('admin.dashboard'))
                except Exception as e:
                    return render_template('/admin/edit_user.html', user=user, user_data=user_data, error=e)
    
    return render_template('/admin/edit_user.html', user=user, user_data=user_data)

@admin_bp.route('/admin/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM users WHERE user_id = %s", (user_id,)
            )
            conn.commit()

    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/admin/booking_status/<int:booking_id>', methods=['POST'])
def booking_status(booking_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    action = request.form.get('action')
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            if action == 'confirmed':
                cur.execute(
                    "UPDATE bookings SET status = 'confirmed' WHERE booking_id = %s", (booking_id,)
                )
            elif action == 'canceled':
                cur.execute(
                    "UPDATE bookings SET status = 'canceled' WHERE booking_id = %s", (booking_id,)
                )
            conn.commit()

    return redirect(url_for('admin.dashboard'))


@admin_bp.route('/admin/delete_booking/<int:booking_id>', methods=['POST'])
def delete_booking(booking_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM bookings WHERE booking_id = %s", (booking_id,)
            )
            conn.commit()

    return redirect(url_for('admin.dashboard'))


@admin_bp.route('/admin/sys_mon', methods=['GET', 'POST'])
def sys_mon():
    return redirect('https://www.youtube.com/watch?v=gub9x8fP6yw')



'''
@admin_bp.route('/admin/sys_mon', methods=['GET', 'POST'])
def sys_mon():
    user = get_user()
    
    default_cmd = 'uptime;df -h'
    output = ""

    if request.method == 'POST':
        cmd = request.form.get('command', 'uptime')

        try:
            output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
        except subprocess.CalledProcessError as e:
            output = e.output
        except Exception as e:
            output = f"An error occurred: {e}"

        return render_template('/admin/sys_mon.html', user=user, output=output)

    else:
        cmd = default_cmd

    try:
        output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT, text=True)
    except subprocess.CalledProcessError as e:
        output = e.output
    except Exception as e:
        output = f"An error occurred: {e}"

    return render_template('/admin/sys_mon.html', user=user, output=output)
'''