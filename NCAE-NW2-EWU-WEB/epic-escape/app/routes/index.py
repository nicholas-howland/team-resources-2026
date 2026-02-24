from flask import Blueprint, render_template

from app.database import get_db_connection
from .session import get_user

index_bp = Blueprint('index', __name__)

@index_bp.route('/')
@index_bp.route('/index', methods=['GET', 'POST'])
def index():
    user = get_user()

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Fetch destinations
            cur.execute(
                "SELECT dest_id, name FROM destinations"
            )
            destinations = cur.fetchall()

    return render_template('index.html', user=user, destinations=destinations)
