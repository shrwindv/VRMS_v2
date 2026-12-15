from tkinter import *
from tkinter import ttk
import importlib
import sys
import customtkinter as ctk
from tkinter import messagebox as mbox
from pages.authentication import Auth_Page

# App Palletes
PALETTE = {
    "bg_app": ("#eaf3f6", "#0f172a"),
    "sidebar": ("#dceef3", "#13222b"),
    "card": ("#ffffff", "#1e293b"),
    "border": ("#d5e2e7", "#334155"),
    "text_dark": ("#1e293b", "#f1f5f9"),
    "text_muted": ("#64748b", "#94a3b8"),
    "teal_dark": ("#0b6e78", "#0e7490"),
    "teal_hover": ("#095860", "#155e75"),
}


class Authentication(ctk.CTk):
    def __init__ (self):
        super().__init__()
        ctk.set_appearance_mode("light")

        self.style = ttk.Style()
        self.auth = Auth_Page()
        self.title("Authentication")
        self.geometry("700x400")
        self.configure(fg_color=PALETTE["bg_app"])
        self.resizable(False, False)

        self.error = False
        self.switch_page("login")

    @staticmethod
    def change_color(e, color):
        e.widget.config(background=color)

    def login(self):
        header = ctk.CTkFrame(
            master=self,
            height=50,
            corner_radius=0,
            fg_color=PALETTE["teal_dark"]
        )
        header.pack(side="top", fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            master=header,
            text="Vehicle Rental Management System",
            font=("Segoe UI", 20, "bold"),
            text_color=PALETTE["text_dark"],
            justify = "center"
        ).pack(padx=24, pady=12)
        
        ctk.CTkLabel(
            master=self,
            text = "Please log in to continue",
            font = ("Comic sans MS", 15),
            justify = "center",
            text_color=PALETTE["text_muted"]
        ).pack(pady = (40, 0))

        self.error_mess = ctk.CTkLabel(
            master=self,
            text="Incorrect Username or Password.",
            fg_color=PALETTE["bg_app"],
            font=("Segoe UI", 10),
            text_color=PALETTE["bg_app"] # change color when error
        )
        self.error_mess.pack(pady=(0, 10))

        ctk.CTkLabel(
            master=self,
            text="Username:",
            fg_color=PALETTE["bg_app"],
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=(85, 0))

        self.user_entry = ctk.CTkEntry(self, width=530)
        self.user_entry.pack(padx=24, pady=(5, 8))

        ctk.CTkLabel(
            master=self,
            text="Password:",
            fg_color=PALETTE["bg_app"],
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=(85, 0))

        self.pass_entry = ctk.CTkEntry(self, width=530, show="•")
        self.pass_entry.pack(padx=24, pady=(5, 8))
        
        self.login_btn = ctk.CTkButton(
            master=self,
            text="Sign in",
            font=("Segoe UI", 11, "bold"),
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"],
            text_color="#ffffff",
            corner_radius=5,
            height=27,
            width=100,
            command=lambda: self.sign_in(),
        )
        self.login_btn.pack()
        

        reg_btn = ctk.CTkButton(
            self,
            text="Don't have an account? Sign up",
            font=("Segoe UI", 11, "bold"),
            fg_color=PALETTE["bg_app"],
            hover_color=PALETTE["bg_app"],
            text_color=PALETTE["text_dark"],
            corner_radius=0,
            height=27,
            width=100,
            command=lambda: self.switch_page("register"),
        )
        reg_btn.pack(pady=(10, 0))

    def register(self):
        header = ctk.CTkFrame(
            master=self,
            height=44,
            corner_radius=0,
            fg_color=PALETTE["teal_dark"],
        )
        header.pack(side="top", fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            master=header,
            text="Vehicle Rental Management System",
            font=("Segoe UI", 18, "bold"),
            text_color="#ffffff",
        ).pack(pady=8)

        body = ctk.CTkFrame(
            master=self,
            corner_radius=0,
            fg_color=PALETTE["bg_app"],
        )
        body.pack(fill="both", expand=True, padx=48, pady=(14, 10))

        def make_pair(left_label, left_attr, right_label, right_attr, is_pass=False):
            row = ctk.CTkFrame(body, fg_color="transparent")
            row.pack(fill="x", pady=(0, 10))

            left_col = ctk.CTkFrame(row, fg_color="transparent")
            left_col.pack(side="left", fill="x", expand=True, padx=(0, 10))
            ctk.CTkLabel(
                left_col, text=left_label, font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
            ).pack(anchor="w", pady=(0, 3))
            left_entry = ctk.CTkEntry(
                left_col, height=28, corner_radius=6, show="*" if is_pass else ""
            )
            left_entry.pack(fill="x")
            setattr(self, left_attr, left_entry)

            right_col = ctk.CTkFrame(row, fg_color="transparent")
            right_col.pack(side="left", fill="x", expand=True, padx=(10, 0))
            ctk.CTkLabel(
                right_col, text=right_label, font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
            ).pack(anchor="w", pady=(0, 3))
            right_entry = ctk.CTkEntry(
                right_col, height=28, corner_radius=6, show="*" if is_pass else ""
            )
            right_entry.pack(fill="x")
            setattr(self, right_attr, right_entry)

        make_pair("Last Name:", "lname", "First Name:", "fname")
        make_pair("Username:", "username", "Contact Number:", "con")
        make_pair("Password:", "epass", "Confirm Password:", "cpass", is_pass=True)

        ctk.CTkButton(
            body,
            text="Register",
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"],
            font=("Segoe UI", 12, "bold"),
            text_color="#ffffff",
            corner_radius=6,
            height=32,
            width=160,
            command=self.register_account,
        ).pack(pady=(8, 4))

        ctk.CTkButton(
            body,
            text="Already have an account? Sign in",
            font=("Segoe UI", 11, "bold"),
            fg_color="transparent",
            hover_color=PALETTE["bg_app"],
            text_color=PALETTE["text_dark"],
            corner_radius=0,
            height=22,
            width=220,
            command=lambda: self.switch_page("login"),
        ).pack()
    def sign_in(self):
        username_val = self.user_entry.get().strip()
        password_val = self.pass_entry.get().strip()

        if not username_val or not password_val:
            mbox.showerror("Error", "Please enter your username and password.")
            self.user_entry.focus()
            return
        id, role = self.auth.verify_login(username_val, password_val)
        self._id = id
        self.role = role
        
        if id != 0 and role == 'admin':
            from admin.content import MainContent
            user_id = self._id
            self.destroy()
            MainContent(user_id, on_logout=self.open_auth)
            
        elif id != 0 and role == 'customer':
            if "users.dashboard" in sys.modules:
                importlib.reload(sys.modules["users.dashboard"])
            from users.dashboard import Dashboard
            self.destroy()
            Dashboard(self._id, on_logout=self.open_auth)

        else:
            self.error_mess.configure(text_color="red")
            self.user_entry.delete(0, "end")
            self.pass_entry.delete(0, "end")
            self.pass_entry.focus_set()

    def register_account(self):
        lname = self.lname.get().strip()
        fname = self.fname.get().strip()
        username = self.username.get().strip()
        contact = self.con.get().strip()
        role = "customer"
        password = self.epass.get().strip()
        confirm_password = self.cpass.get().strip()

        if not all([fname, lname, username, password, confirm_password]):
            mbox.showerror("Error", "Please fill in all required fields.")
            return

        if password != confirm_password:
            mbox.showerror("Error", "Password doesn't match.")
            self.cpass.delete(0, "end")
            self.epass.delete(0, "end")
            return

        ok, msg = self.auth.register(
            fname, "", lname, username, contact, "", password, role
        )
        if ok:
            mbox.showinfo("Success", msg)
            self.switch_page("login")
        else:
            mbox.showerror("Registration Failed", msg)

    def switch_page(self, page_name):
        # Clear previous page widgets
        for widget in self.winfo_children():
            widget.destroy()

        if page_name == "login":
            self.login()
        else:
            self.register()

    def open_auth(self):
        auth = Authentication()
        auth.mainloop()

if __name__ == "__main__":
    auth = Authentication()
    auth.mainloop()