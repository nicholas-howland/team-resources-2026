from flask import Blueprint, request, render_template

from app.database import get_db_connection
from .session import get_user

search_bp = Blueprint('search', __name__)

@search_bp.route('/search', methods=['GET', 'POST'])
def search():
    user = get_user()

    query = request.form.get('query')

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Example sql injection: ' UNION SELECT 1, username, password_hash FROM users--
            requestDATA = (query, f"%{query}%")
            SQLBODY = "SELECT package_id, title, description FROM packages WHERE title = %s OR description ILIKE %s"
            cur.execute(SQLBODY, requestDATA)
            results = cur.fetchall()

            return render_template('search.html', user=user, results=results, query=query)
