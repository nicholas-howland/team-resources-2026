from flask import Blueprint, render_template, redirect, url_for, request, current_app
from werkzeug.utils import secure_filename
import os

from .session import get_user
from app.database import get_db_connection

package_bp = Blueprint('packages', __name__)

@package_bp.route('/package/<int:package_id>')
def view_package(package_id):
    user = get_user()

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT package_id, title, price, description, image_url FROM packages WHERE package_id = %s", (package_id,)
            )
            package = cur.fetchone()
    
    return render_template('view_package.html', user=user, package=package)

@package_bp.route('/packages/create', methods=['GET', 'POST'])
def add_package():
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            # Fetch destination ID
            cur.execute(
                "SELECT dest_id, name FROM destinations"
            )
            destinations = cur.fetchall()

            if request.method == 'POST':
                dest_id = request.form.get('dest_id')
                title = request.form.get('title')
                description = request.form.get('description')
                price = request.form.get('price')
                image = request.files.get('image')

                image_url = None
                if image:
                    filename = secure_filename(image.filename)
                    app_upload_folder = current_app.config['UPLOAD_FOLDER']
                    upload_folder = os.path.join(app_upload_folder, 'packages')
                    
                    os.makedirs(upload_folder, exist_ok=True)
                    image.save(os.path.join(upload_folder, filename))
                    image_url = os.path.join('images/packages', filename)
                    print(image_url)

                try:
                    # Vuln Query: Name', 'Malious Description', 500.00, 'image.jpg'); INSERT INTO users (username, password_hash, email, role) VALUES ('evil', 'ZXZpbHVzZXI=', 'evil@evil.com', 'admin'); --
                    sqlStatement = """
                        INSERT INTO packages (dest_id, title, description, price, image_url)
                        VALUES (%s,%s,%s,%s,%s)
                        """
                    cur.execute(
                        sqlStatement,(dest_id, title, description, price, image_url)
                    )
                    conn.commit()

                    return render_template('/admin/add_package.html', user=user, destinations=destinations, success='Added package')
                except Exception as e:
                    return render_template('/admin/add_package.html', user=user, destinations=destinations, error=e)
    
    return render_template('/admin/add_package.html', user=user, destinations=destinations)

@package_bp.route('/admin/edit_package/<int:package_id>', methods=['GET', 'POST'])
def edit_package(package_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT package_id, title, description, price FROM packages WHERE package_id = %s", (package_id,)
            )
            package = cur.fetchone()
    
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        price = request.form.get('price')

        try:
            with get_db_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        UPDATE packages
                        SET title = %s, description = %s, price = %s
                        WHERE package_id = %s
                        """, (title, description, price, package_id)
                    )
                    conn.commit()

                    return render_template('/admin/edit_package.html', user=user, success='Successfully updated package!', package=package)
        
        except Exception as e:
            return render_template('/admin/edit_package.html', user=user, error=e, package=package)

    return render_template('/admin/edit_package.html', user=user, package=package)

@package_bp.route('/admin/delete_package/<int:package_id>', methods=['POST'])
def delete_package(package_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM packages WHERE package_id = %s", (package_id,)
            )
            conn.commit()

    return redirect(url_for('admin.dashboard'))
