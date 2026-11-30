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
        ctk.CTkButton(self, text="hi").pack(pady=10)
        ctk.CTkButton(
            self,
            text="Login",
            command=lambda: self.switch_page("login")
        ).pack(pady=10)

    def sign_in(self):
        username_val = self.user_entry.get().strip()
        password_val = self.pass_entry.get().strip()

        if not username_val or not password_val:
            mbox.showerror("Error", "Please enter your username and password.")
            self.user_entry.focus()
            return
        id = self.auth.verify_login(username_val, password_val)
        self._id = id
        
        if id != 0:
            from admin.content import MainContent
            self.withdraw()
            MainContent(self._id)
        else:
            self.error_mess.configure(text_color="red")
            self.user_entry.delete(0, "end")
            self.pass_entry.delete(0, "end")
            self.pass_entry.focus_set()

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