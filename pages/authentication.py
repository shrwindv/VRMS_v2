from .database import Database
import sqlite3

class Auth_Page(Database):
    def verify_login(self, username, password):
        self.cursor.execute("""
            SELECT user_id, user_fname, role FROM users
            WHERE username = ? AND password = ?
        """, (username, password))
        
        user = self.cursor.fetchone()
        
        if user:
            return user[0], user[2]
        else:
            return 0, False
    def register(self, fname, mname, lname, username, contact, email, address, password, role):
        try:
            self.cursor.execute(
                """
                INSERT INTO users (
                    user_fname,
                    user_mname,
                    user_lname,
                    username,
                    contact_num,
                    email,
                    address,
                    password,
                    role
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (fname, mname, lname, username, contact, email, address, password, role),
            )
            self.conn.commit()
            return True, "Account registered successfully."
        except sqlite3.IntegrityError as e:
            self.conn.rollback()
            return False, f"Username or email already exists ({e})."
        except sqlite3.Error as e:
            self.conn.rollback()
            return False, f"Database error: {e}"
        