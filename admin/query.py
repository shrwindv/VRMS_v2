import sys
from pathlib import Path

system_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(system_dir))
from pages.database import Database

class Query(Database):
    def __init__(self):
        super().__init__()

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
            SELECT u.user_id,
                   u.user_fname,
                   u.user_mname,
                   u.user_lname,
                   v.vehicle_id,
                   v.plate_no,
                   v.vehicle_name,
                   r.vehicle_id,
                   r.user_id,
                   r.rented_at,
                   r.return_at,
                   r.status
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

