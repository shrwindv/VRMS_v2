import sys
from pathlib import Path

system_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(system_dir))
from pages.database import Database

class Query(Database):
    def __init__(self):
        super().__init__()

    def get_vehiclesToRent(self):
        self.cursor.execute("""SELECT
                v.vehicle_id,
                plate_no,
                vehicle_name,
                vehicle_price
            FROM vehicle v
            WHERE NOT EXISTS (
                SELECT 1
                FROM rental r
                WHERE r.vehicle_id = v.vehicle_id
                AND r.status IN ('rented', 'reserved')
            )
        """)
        return self.cursor.fetchall()

    def get_user_by_id(self, user_id):
        self.cursor.execute("""
            SELECT * FROM users WHERE user_id = ?
        """, (user_id,))
        user = self.cursor.fetchone()
        return user

    def get_vhByID(self, id):
        self.cursor.execute("""
            SELECT
                description,
                file_name
            FROM vehicle WHERE vehicle_id = ?
        """, (id,))
        user = self.cursor.fetchone()
        return user
    
    def get_userName(self, id):
        self.cursor.execute("""
            SELECT
                user_lname || ', ' || user_fname
            FROM users WHERE user_id = ?
        """, (id,))
        user = self.cursor.fetchone()
        return user[0]