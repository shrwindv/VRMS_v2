from .database import Database

class Auth_Page(Database):
    def verify_login(self, username, password):
        self.cursor.execute("""
            SELECT user_id, user_fname, role FROM users
            WHERE username = ? AND password = ?
        """, (username, password))
        
        user = self.cursor.fetchone()
        
        if user:
            return user[0]
        else:
            return 0

    def register(self, fname, mname, lname, username, contact, email, address, password, role):
         self.cursor.execute("""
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
        """, (fname, mname, lname, username, contact, email, address, password, role))