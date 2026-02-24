import logging
import psycopg2
from .connection import get_db_connection

def create_tables():
    tables = (
        # Create users table
        """
        CREATE TABLE users (
            user_id SERIAL PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            role VARCHAR(15) DEFAULT 'user',
            balance DECIMAL(10, 2) DEFAULT 0.00
        )
        """,
        # Create destinations table
        """
        CREATE TABLE destinations (
            dest_id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            description TEXT,
            image_url VARCHAR(255)
        )
        """,
        # Create package table
        """
        CREATE TABLE packages (
            package_id SERIAL PRIMARY KEY,
            dest_id INTEGER REFERENCES destinations(dest_id) ON DELETE CASCADE,
            title VARCHAR(100) NOT NULL,
            description TEXT,
            price DECIMAL(10, 2) NOT NULL,
            image_url VARCHAR(255)
        )
        """,
        # Create bookings table
        """
        CREATE TABLE bookings (
            booking_id SERIAL PRIMARY KEY,
            user_id INTEGER REFERENCES users(user_id) ON DELETE CASCADE,
            package_id INTEGER REFERENCES packages(package_id) ON DELETE CASCADE,
            booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            amount DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
            status VARCHAR(20) DEFAULT 'confirmed'
        )
        """,
        # Create reviews table
        """
        CREATE TABLE reviews (
            review_id SERIAL PRIMARY KEY,
            user_id INTEGER REFERENCES users(user_id) ON DELETE CASCADE,
            package_id INTEGER REFERENCES packages(package_id) ON DELETE CASCADE,
            rating INTEGER CHECK (rating >= 1.0 AND rating <= 5.0)
        )
        """,
        # Create contact_us table
        """
        CREATE TABLE contact_us (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            email VARCHAR(100) NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL
        )
        """,
        # Create sessions table
        """
        CREATE TABLE sessions (
            id SERIAL PRIMARY KEY,
            user_id INTEGER NOT NULL,
            jwt_token TEXT UNIQUE NOT NULL,
            expires_at TIMESTAMP NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        )
        """,
        ### Insert Data
        # Insert into users
        """
        INSERT INTO users (username, password_hash, email, role) VALUES 
            ('admin', '3c52ccc89d3279d3d1f1da203449e13907e839be1db0f05fdc059ae51b0b7054', 'admin@epicescape.com', 'admin'),
            ('user1', 'a4e4570c263dbfe7e7b01c451f5121f025c7bba885bb3c373ba4a578b4a7dca4', 'user1@epicescape.com', 'user'),
            ('user2', '3572d6025a6a37430c17cbd8356d53a3a1d394ded158811d973018f4b2d15f3b', 'user2@epicscape.com', 'user')

        ON CONFLICT (username) DO NOTHING
        """,
        # Insert into destinations
        """
        INSERT INTO destinations (name, description, image_url) VALUES
            ('Italy', 'Experience the rich culture, history, and cuisine of Italy, from the
            ancient ruins of Rome to the romantic canals of Venice and the stunning landscapes of Tuscany.', 'images/destinations/italy.jpg'),
            ('Paris', 'The city of light, known for its art, fashion, and culture', 'images/destinations/paris.jpg'),
            ('New York', 'The Big Apple, famous for its skyline, vibrant culture, and pizza.', 'images/destinations/new_york.jpg'),
            ('Tokyo', 'A bustling metropolis known for its modernity and tradition.', 'images/destinations/tokyo.jpg')
        """,
        # Insert into packages
        """
        INSERT INTO packages (dest_id, title, description, price, image_url) VALUES
            (1, 'Italy - Rome City Tour', 'Explore the iconic landmarks of Rome, including the Colosseum, the Roman Forum, and the Vatican City.', 85.00, 'images/packages/rome_city.jpg'),
            (1, 'Italy - Venice Gondola Ride', 'Enjoy a romantic gondola ride through the enchanting canals of Venice.', 70.00, 'images/packages/venice_gondola_ride.jpg'),
            (1, 'Italy - Tuscany Wine Tasting', 'Join us for a delightful wine tasting experience in the picturesque vineyards of Tuscany.', 120.00, 'images/packages/tuscany_wine_tasting.jpg'),
            (1, 'Italy - Amalfi Coast Day Trip', 'Take a scenic day trip along the stunning Amalfi Coast, visiting charming coastal towns and enjoying breathtaking views.', 150.00, 
                'images/packages/amalfi_coast_trip.jpg'),
            (2, 'Paris Sightseeing Tour', 'Immerse yourself in the magic of Paris with 
            our comprehensive sightseeing tour. Explore iconic landmarks such as the Eiffel Tower, 
            Notre-Dame Cathedral, and the Louvre Museum. Enjoy a guided experience that combines rich history, 
            cultural insights, and stunning views, ensuring you dont miss a moment of the City of Light.', 99.99, 'images/packages/paris-sightseeing.jpg'),
            (2, 'Eiffel Tower Evening Dinner', 'Elevate your dining experience with an exquisite evening dinner at 
            the Eiffel Tower. Savor gourmet cuisine while taking in breathtaking panoramic views of Paris at sunset. 
            This romantic setting is perfect for couples and offers a unique atmosphere where you can indulge in fine 
            dining against the backdrop of one of the worlds most recognizable landmarks.', 150.00, 'images/packages/paris-dinner.jpg'),
            (3, 'New York City Bus Tour', 'Discover the vibrant streets of New York City with our convenient bus tour. 
            Traverse through iconic neighborhoods and must-see attractions, including Times Square, Central Park, 
            and the Statue of Liberty. With multiple stops, you can hop on and off at your leisure, allowing you to 
            explore the city at your own pace while experiencing the energy of the Big Apple.', 59.99, 'images/packages/nyc_bus_tour.jpg'),
            (3, 'Empire State Building Observation Deck', 'Experience breathtaking panoramic views of the Manhattan skyline from the 70th floor 
            of Rockefeller Center. With a spacious observation deck, visitors can enjoy stunning vistas of Central Park, the Empire State Building, 
            and beyond. Ideal for capturing unforgettable photos, especially at sunset.', 45.99, 'images/packages/nyc_observation_deck.jpg'),
            (4, 'Toyko Cultural Experience', 'Dive into the rich traditions and modern marvels of Tokyo with our 
            cultural experience package. Participate in a traditional tea ceremony, visit historic temples, and 
            explore contemporary art galleries. This package is designed to provide a deep understanding of Japans 
            unique culture, blending ancient practices with cutting-edge innovation, all while enjoying local delicacies.', 120.00, 'images/packages/tokyo_experience.jpg'),
            (4, 'Climb Mount Fuji', 'Embark on a memorable journey to Japans iconic Mount Fuji, where stunning landscapes and cultural experiences await. This guided tour is perfect for both 
            nature enthusiasts and those seeking a deeper understanding of this majestic symbol of Japan.', 200.00, 'images/packages/mount_fuji.jpg')
        """,
        # Insert into bookings
        """
        INSERT INTO bookings (user_id, package_id, booking_date, status) VALUES
            (2, 1, NOW(), 'confirmed'),
            (2, 2, NOW(), 'confirmed'),
            (3, 3, NOW(), 'confirmed')
        """,
        # Insert into reviews
        """ 
        INSERT INTO reviews (user_id, package_id, rating) VALUES
            (2, 1, 4),
            (2, 2, 5),
            (2, 3, 4),
            (2, 4, 4),
            (2, 5, 4),
            (2, 6, 5),
            (2, 7, 4),
            (2, 8, 5),
            (2, 9, 5),
            (3, 10, 5)
        """
    )

    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        for table in tables:
            try:
                cur.execute(table)
            except Exception as e:
                logging.error(f"Error executing query: {e}")
            
        cur.close()
        conn.commit()
    except (Exception, psycopg2.DatabaseError) as error:
        logging.error(f"Database error: {error}")
        if conn is not None:
            conn.rollback()  # Rollback the transaction in case of error
    finally:
        if conn is not None:
            conn.close()
