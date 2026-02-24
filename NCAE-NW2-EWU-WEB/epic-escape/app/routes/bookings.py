from flask import Blueprint, redirect, url_for, render_template, request, session
from app.jwt_utils import is_user_authenticated

from .session import get_user
from app.database import get_db_connection

booking_bp = Blueprint('bookings', __name__)

@booking_bp.route('/booking/<int:package_id>', methods=['GET', 'POST'])
def create_booking(package_id):
    user = get_user()

    if not user:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT title, price, description FROM packages WHERE package_id = %s", (package_id,)
            )
            package = cur.fetchone()
    
    if request.method == 'POST':
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT price FROM packages WHERE package_id = %s", (package_id,)
                )
                package_price = cur.fetchone()

                if not package_price:
                    return render_template('create_booking.html', user=user, package=package, error='Package not found.')

                amount = package_price[0]

                # Fetch user's balance
                cur.execute(
                    "SELECT balance FROM users WHERE user_id = %s", (user.user_id,)
                )
                balance = cur.fetchone()[0]

                if balance < amount:
                    return render_template('create_booking.html', user=user, package=package, 
                                           error=f'Insufficient funds. Your balance is ${balance}')

                # Deduct amount from balance
                new_balance = balance - amount
                cur.execute(
                    "UPDATE users SET balance = %s WHERE user_id = %s", (new_balance, user.user_id)
                )

                # Record booking
                cur.execute(
                    """
                    INSERT INTO bookings (user_id, package_id, booking_date, amount, status) 
                    VALUES (%s, %s, NOW(), %s, 'pending')
                    """, (user.user_id, package_id, amount)
                )
                conn.commit()

                return render_template('create_booking.html', user=user, package=package,
                                       success='Successfully booked package!')

    return render_template('create_booking.html', user=user, package=package)
