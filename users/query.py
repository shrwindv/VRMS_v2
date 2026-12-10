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

    def get_user_by_id(self, user_id):
        self.cursor.execute("""
            SELECT * FROM users WHERE user_id = ?
        """, (user_id,))
        user = self.cursor.fetchone()
        return user
