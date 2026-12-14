import sys
from pathlib import Path

system_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(system_dir))
from pages.database import Database

class Query(Database):
    def __init__(self):
        super().__init__()

    def get_unreturnedVH(self):
        self.cursor.execute("""SELECT
                r.rent_id,
                CONCAT(u.user_lname, ', ', u.user_fname) AS user,
                u.contact_num,
                CONCAT(v.plate_no, ' - ', v.vehicle_name) AS vehicle_detail,
                return_at
            FROM rental r
            INNER JOIN users u ON u.user_id = r.user_id
            INNER JOIN vehicle v ON v.vehicle_id = r.vehicle_id
            WHERE r.status = 'rented'
        """)
        return self.cursor.fetchall()

    def get_vehiclesToRent(self):
        self.cursor.execute("""SELECT
                v.vehicle_id,
                CONCAT(v.plate_no, ' - ', v.vehicle_name) AS vehicle
            FROM vehicle v
            WHERE NOT EXISTS (
                SELECT 1
                FROM rental r
                WHERE r.vehicle_id = v.vehicle_id
                AND r.status IN ('rented', 'reserved')
            )
        """)
        return self.cursor.fetchall()

    def get_usersToRent(self):
        self.cursor.execute("""SELECT
                u.user_id,
                CONCAT(u.user_lname, ', ', u.user_fname) AS user
            FROM users u
            WHERE NOT EXISTS (
                SELECT 1
                FROM rental r
                WHERE r.user_id = u.user_id
                AND r.status IN ('rented', 'reserved')
            ) AND u.role = 'customer'
        """)
        return self.cursor.fetchall()

    def get_users(self):
        self.cursor.execute("SELECT * FROM USERS WHERE role == 'customer'")
        return self.cursor.fetchall()

    def get_vehicles(self):
        self.cursor.execute("SELECT * FROM vehicle")
        num = self.cursor.fetchall()
        return num

    def get_user_by_id(self, user_id):
        self.cursor.execute("""
            SELECT * FROM users WHERE user_id = ?
        """, (user_id,))
        user = self.cursor.fetchone()
        return user

    def count_users(self):
        self.cursor.execute("""
            SELECT COUNT(*) FROM users WHERE role != "admin"
        """)
        num = self.cursor.fetchone()
        return num[0]

    def count_vehicles(self):
        self.cursor.execute("""
            SELECT COUNT(*) FROM vehicle
        """)
        num = self.cursor.fetchone()
        return num[0]
    
    def count_unreturned(self):
        self.cursor.execute("""
                SELECT COUNT(*) FROM rental WHERE status = "rented"
        """)
        num = self.cursor.fetchone()
        return num[0]

    def dashboard_tb(self):
        self.cursor.execute("""
            SELECT CONCAT(u.user_lname || ', ' || u.user_fname),
                   CONCAT(v.plate_no || ' - ' || v.vehicle_name),
                   r.rented_at,
                   r.return_at
                FROM rental r
            INNER JOIN vehicle v ON v.vehicle_id = r.vehicle_id
            INNER JOIN users u ON u.user_id = r.user_id
            WHERE r.status = 'rented'
            
            LIMIT 10
        """)
        num = self.cursor.fetchall()
        return num

    def add_vehicle(self, plate, name, price, desc, img) -> None:
        self.cursor.execute("""
            INSERT INTO vehicle (
                plate_no, vehicle_name, vehicle_price, file_name, description
            ) VALUES ( ?,?,?,?,? )
        """, (plate, name, price, img, desc))
        self.conn.commit() 

    def delete_vehicle(self, id) -> None:
        self.cursor.execute("DELETE FROM vehicle WHERE vehicle_id = ?", (id,))
        self.conn.commit() 

    def edit_vehicle(self, v_id, plate, name, price, desc, img) -> None:
        self.cursor.execute("""
            UPDATE vehicle 
                SET 
                    plate_no = ?,
                    vehicle_name = ?,
                    vehicle_price = ?,
                    file_name = ?,
                    description = ?
                WHERE
                    vehicle_id = ?
        """, (plate, name, price, img, desc, v_id))
        self.conn.commit()

    def add_user(self, fname, lname, username, contact, address, role) -> None:
        self.cursor.execute("""
            INSERT INTO users (user_fname, user_lname, username, contact_num, address, password, role)
            VALUES (?,?,?,?,?,?,?)
        """, (fname, lname, username, contact, address, lname, role))
        self.conn.commit()

    def edit_user(self, id, fname, lname, username, contact, address, role) -> None:
        self.cursor.execute("""
            UPDATE users
                SET user_fname = ?,
                    user_lname = ?,
                    username = ?,
                    contact_num = ?,
                    address = ?,
                    role = ?
                WHERE user_id = ?
        """, (fname, lname, username, contact, address, role, id))
        self.conn.commit()

    def delete_user(self, id) -> None:
        self.cursor.execute("DELETE FROM users WHERE user_id = ?", (id,))
        self.conn.commit()

    def add_rental(self, user, vehicle, rent, return_date):
        self.cursor.execute("PRAGMA foreign_keys = ON;")
        self.cursor.execute("""
            INSERT INTO rental (user_id, vehicle_id, status, rented_at, return_at)
            VALUES (?,?,?,?,?)
        """, (user, vehicle, "rented", rent, return_date))
        self.conn.commit()

    def return_rental(self, rent_id, returned_at):
        self.cursor.execute(
            """
            UPDATE rental
            SET status = 'returned', return_at = ?
            WHERE rent_id = ?
            """,
            (returned_at, rent_id),
        )
        self.conn.commit()

    def history(self):
        self.cursor.execute("""
            SELECT
                CONCAT(u.user_lname || ', ' || u.user_fname),
                CONCAT(v.plate_no || ' - ' || v.vehicle_name),
                rented_at,
                r.status
            FROM rental r
            INNER JOIN users u ON u.user_id = r.user_id
            INNER JOIN vehicle v ON v.vehicle_id = r.vehicle_id
            ORDER BY
                CASE r.status
                        WHEN 'reserved' THEN 1
                        WHEN 'rented' THEN 2
                        WHEN 'returned' THEN 3
                        ELSE 4
                    END ASC,
                r.return_at DESC
        """)
        return self.cursor.fetchall()