import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("rental_system.db")
        self.cursor = self.conn.cursor()

        # self.cursor.execute("DROP TABLE IF EXISTS users")
        # self.cursor.execute("DROP TABLE IF EXISTS rental")

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_fname TEXT NOT NULL,
                user_lname TEXT NOT NULL,
                username TEXT UNIQUE NOT NULL,
                contact_num TEXT UNIQUE NOT NULL,
                address TEXT NOT NULL,
                role TEXT CHECK(role IN ('customer', 'admin')) DEFAULT 'customer',
                password TEXT NOT NULL
            )
        """)
        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicle (
                vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
                plate_no TEXT NOT NULL,
                vehicle_name TEXT NOT NULL,
                vehicle_price REAL NOT NULL,
                file_name TEXT NOT NULL,
                description TEXT
            )
        """)
        
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS rental (
                rent_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                vehicle_id INTEGER NOT NULL,
                status TEXT CHECK(status IN('reserved', 'rented', 'returned')) DEFAULT 'rented',
                rented_at TEXT DEFAULT CURRENT_TIMESTAMP,
                return_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id),
                FOREIGN KEY (vehicle_id) REFERENCES vehicle(vehicle_id)
            )
        """)

        
        # 4. Payment Table
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS payment (
                payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                rental_id INTEGER NOT NULL,
                payment_date TEXT NOT NULL,
                status TEXT CHECK(status IN ('paid', 'pending', 'refunded')) DEFAULT 'pending',
                FOREIGN KEY (rental_id) REFERENCES rental(rent_id)
            )
        """)

        # # Hardcoded Admin
        # self.cursor.execute("""
        #     INSERT OR IGNORE INTO users (
        #         user_fname, user_lname, username, contact_num, address, password, role
        #     ) VALUES (
        #         'Sherwin Dave', 'Parado', 'shrwndave', '09317445560', 'Headquarters', 'admin123', 'admin'
        #     )
        # """)
        self.conn.commit()
