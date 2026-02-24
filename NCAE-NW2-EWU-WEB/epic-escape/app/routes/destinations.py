from flask import Blueprint, render_template, redirect, url_for, render_template_string, request, current_app
from werkzeug.utils import secure_filename
import os

from app.database import get_db_connection
from .session import get_user

destination_bp = Blueprint('destinations', __name__)

@destination_bp.route('/destinations')
def destinations():
    user = get_user()

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM destinations"
            )
            all_destinations = cur.fetchall()

    return render_template('destinations.html', user=user, destinations=all_destinations)

@destination_bp.route('/destination/<string:name>')
def destination(name):
    user = get_user()

    name = name.replace('_', ' ')
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM destinations WHERE LOWER(name) = %s", (name.lower(),)
            )
            destination = cur.fetchone()

            if destination is None:
                return render_template('view_destination.html', user=user, error='Destination not found.')
            
            dest_id = destination[0]

            user_id = user.user_id if user else None

            cur.execute(
                """
                SELECT 
                    p.package_id,
                    p.title,
                    p.description,
                    p.price,
                    p.image_url,
                    COALESCE(AVG(r.rating), 0) AS avg_rating,
                    COUNT(CASE WHEN b.status != 'canceled' THEN b.booking_id END) > 0 as is_booked
                FROM 
                    packages p
                LEFT JOIN 
                    reviews r ON p.package_id = r.package_id
                LEFT JOIN 
                    bookings b ON p.package_id = b.package_id AND b.user_id = %s
                WHERE 
                    p.dest_id = %s
                GROUP BY 
                    p.package_id
                """, (user_id, dest_id)
            )
            packages = cur.fetchall()

    return render_template('view_destination.html', user=user, destination=destination, packages=packages)


#using prepared statement to block insert
@destination_bp.route('/destinations/create', methods=['GET', 'POST'])
def add_destination():
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
       
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        image = request.files.get('image')

        image_url = None
        if image:
            filename = secure_filename(image.filename)
            app_upload_folder = current_app.config['UPLOAD_FOLDER']
            upload_folder = os.path.join(app_upload_folder, 'destinations')
            os.makedirs(upload_folder, exist_ok=True)

            image.save(os.path.join(upload_folder, filename))
            image_url = os.path.join('images/destinations', filename)

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                # Vuln Query: Name', 'Malious Description', 'image.jpg'); INSERT INTO users (username, password_hash, email, role) VALUES ('evil', 'ZXZpbHVzZXI=', 'evil@evil.com', 'admin'); --
                # Name', 'Malious Description', 'image.jpg'); UPDATE users SET role = 'admin' WHERE user_id = 2; --
                # Insert into database
                try:
                    sqlstatement = """
                        INSERT INTO destinations (name, description, image_url)
                        VALUES (%s,%s,%s)
                        """
                    data = (name, description, image_url)


                    cur.execute(sqlstatement, data)
                    conn.commit()

                    return render_template('/admin/add_destination.html', user=user, success='Successfully added package')
                except Exception as e:
                    return render_template('/admin/add_destination.html', user=user, error=str(e))
    
    return render_template('/admin/add_destination.html', user=user)

@destination_bp.route('/admin/edit_destination/<int:dest_id>', methods=['GET', 'POST'])
def edit_destination(dest_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            if request.method == 'POST':
                name = request.form.get('name')
                description = request.form.get('description')

                try:
                    cur.execute(
                        """
                        UPDATE destinations
                        SET name = %s, description = %s
                        WHERE dest_id = %s
                        """, (name, description, dest_id)
                    )
                    conn.commit()
                    return render_template('/admin/edit_destination.html', user=user, success='Update destination successfully!')    
                except Exception as e:
                    return render_template('/admin/edit_destination.html', user=user, error=e)
        
            cur.execute(
                "SELECT * FROM destinations WHERE dest_id = %s", (dest_id,)
            )
            destination = cur.fetchone()
            
    return render_template('/admin/edit_destination.html', user=user, destination=destination)

@destination_bp.route('/admin/delete_destination/<int:dest_id>', methods=['POST'])
def delete_destination(dest_id):
    user = get_user()

    if not user or not user.is_admin:
        return redirect(url_for('auth.login'))
    
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM destinations WHERE dest_id = %s", (dest_id,)
            )
            conn.commit()

    return redirect(url_for('admin.dashboard'))
