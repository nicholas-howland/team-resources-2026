from flask import Blueprint, render_template, request, url_for, redirect

from app.database import get_db_connection

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/contact_us', methods=['GET', 'POST'])
def submit_contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                try:
                    # Exmaple Vuln Query: '); UPDATE users SET balance = 500 WHERE user_id = 2;--

                    sqlStatement = """
                        INSERT INTO contact_us (name, email, subject, message)
                        VALUES (%s,%s,%s,%s)
                        """

                    data = (name, email, subject, message)


                    cur.execute(
                        sqlStatement, data
                    )
                    conn.commit()
                    
                    return render_template('contact_us.html', 
                                           success='Thanks for contacting us. We will reach out shortly')
                except Exception as e:
                    return render_template('contact_us.html', error=e)
                
    return render_template('contact_us.html')
