from tkinter import *
from tkinter import ttk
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
            text_color=PALETTE["text_dark"],
        ).pack(pady=8)

        body = ctk.CTkFrame(
            master=self,
            corner_radius=0,
            fg_color=PALETTE["bg_app"],
        )
        body.pack(fill="both", expand=True, padx=24, pady=(10, 8))

        # Row 1: Last / First / Middle Name
        for col, (label_txt, attr, w) in enumerate([
            ("Last Name:", "lname", 204),
            ("First Name:", "fname", 204),
            ("Middle Name:", "mname", 204),
        ]):
            pad_r = 16 if col < 2 else 0
            ctk.CTkLabel(
                body, text=label_txt, font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
            ).grid(row=0, column=col, padx=(0, pad_r), pady=(0, 2), sticky="w")

            entry = ctk.CTkEntry(body, width=w, height=26, corner_radius=6)
            entry.grid(row=1, column=col, padx=(0, pad_r), pady=(0, 8), sticky="w")
            setattr(self, attr, entry)

        # Row 2: Username / Email / Contact Number
        for col, (label_txt, attr, w) in enumerate([
            ("Username:", "username", 204),
            ("Email:", "email", 204),
            ("Contact Number:", "con", 204),
        ]):
            pad_r = 16 if col < 2 else 0
            ctk.CTkLabel(
                body, text=label_txt, font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
            ).grid(row=2, column=col, padx=(0, pad_r), pady=(0, 2), sticky="w")

            entry = ctk.CTkEntry(body, width=w, height=26, corner_radius=6)
            entry.grid(row=3, column=col, padx=(0, pad_r), pady=(0, 8), sticky="w")
            setattr(self, attr, entry)

        # Row 3: Address (cols 0-1 = 424px) + Role (col 2 = 204px)
        ctk.CTkLabel(
            body, text="Address:", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
        ).grid(row=4, column=0, columnspan=2, padx=(0, 16), pady=(0, 2), sticky="w")

        self.add = ctk.CTkEntry(body, width=424, height=26, corner_radius=6)
        self.add.grid(row=5, column=0, columnspan=2, padx=(0, 16), pady=(0, 8), sticky="w")

        ctk.CTkLabel(
            body, text="Role:", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
        ).grid(row=4, column=2, pady=(0, 2), sticky="w")

        self.role = ctk.CTkOptionMenu(
            body,
            values=["Admin", "Customer"],
            width=204,
            height=26,
            corner_radius=6,
            fg_color=PALETTE["teal_dark"],
            button_color=PALETTE["teal_hover"],
            button_hover_color=PALETTE["teal_hover"],
            anchor="center",
        )
        self.role.grid(row=5, column=2, pady=(0, 8), sticky="w")

        # Row 4: Password + Confirm Password split evenly (318px each + 16px gap = 652px)
        pass_row = ctk.CTkFrame(
            master=body,
            corner_radius=0,
            fg_color=PALETTE["bg_app"],
        )
        pass_row.grid(row=6, column=0, columnspan=3, pady=(0, 10), sticky="ew")
        pass_row.grid_columnconfigure((0, 1), weight=1, uniform="pass_cols")

        ctk.CTkLabel(
            pass_row, text="Password:", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
        ).grid(row=0, column=0, padx=(0, 8), pady=(0, 2), sticky="w")

        self.epass = ctk.CTkEntry(pass_row, width=318, height=26, corner_radius=6, show="*")
        self.epass.grid(row=1, column=0, padx=(0, 8), sticky="ew")

        ctk.CTkLabel(
            pass_row, text="Confirm Password:", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]
        ).grid(row=0, column=1, padx=(8, 0), pady=(0, 2), sticky="w")

        self.cpass = ctk.CTkEntry(pass_row, width=318, height=26, corner_radius=6, show="*")
        self.cpass.grid(row=1, column=1, padx=(8, 0), sticky="ew")

        # Actions
        ctk.CTkButton(
            body,
            text="Register",
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"],
            font=("Segoe UI", 12, "bold"),
            text_color=PALETTE["text_dark"],
            corner_radius=6,
            height=30,
            width=150,
            command=self.register_account,
        ).grid(row=8, column=0, columnspan=3, pady=(2, 2))

        ctk.CTkButton(
            body,
            text="Already have an account? Sign in",
            font=("Segoe UI", 11, "bold"),
            fg_color="transparent",
            hover_color=PALETTE["bg_app"],
            text_color=PALETTE["text_dark"],
            corner_radius=0,
            height=22,
            width=200,
            command=lambda: self.switch_page("login"),
        ).grid(row=9, column=0, columnspan=3, pady=(0, 0))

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
            self.withdraw()
            MainContent(self._id)
            
        elif id != 0 and role == 'customer':
            from users.content import MainContent
            self.withdraw()
            MainContent(self.id)

        else:
            self.error_mess.configure(text_color="red")
            self.user_entry.delete(0, "end")
            self.pass_entry.delete(0, "end")
            self.pass_entry.focus_set()

    def register_account(self):
        lname = self.lname.get().strip()
        fname = self.fname.get().strip()
        mname = self.mname.get().strip()
        username = self.username.get().strip()
        contact = self.con.get().strip()
        email = self.email.get().strip()
        address = self.add.get().strip()
        role = self.role.get().strip()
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
            fname, mname, lname, username, contact, email, address, password, role.lower()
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

if __name__ == "__main__":
    auth = Authentication()
    auth.mainloop()