import tkinter as tk
from .nav import PALETTE, Navigation
from tkinter import messagebox as mbox
from .query import Query as qry

class MainContent(Navigation):

    def __init__(self, user_id):
        self.window = tk.Tk()  
        self.window.title("Vehicle Rental Management System")
        self.window.minsize(1500, 800)
        self.window.configure(bg="white")
        # self.window.set_appearance_mode("system")

        # Navbar
        self.navbar_frame = tk.Frame(
            self.window,
            bg=PALETTE["teal_dark"][0],
            height=64
        )
        self.navbar_frame.pack(fill="x")
        self.navbar_frame.pack_propagate(False)

        self.title_label = tk.Label(
            self.navbar_frame,
            text="Vehicle Rental Management System",
            bg=PALETTE["teal_dark"][0],
            fg="white",
            font=("Segoe UI", 20, "bold")
        )
        self.title_label.pack(side="left", padx=40)

        tk.Label(
            self.navbar_frame,
            text=f"Welcome {qry().get_user_by_id(user_id)[1]} (Admin)",
            bg=PALETTE["teal_dark"][0],
            fg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(side="right", padx=40)

        # Application body
        self.body = tk.Frame(self.window, bg="white")
        self.body.pack(fill="both", expand=True)

        # Main content area
        self.main_content = tk.Frame(self.body, bg="white")
        self.main_content.pack(side="right", fill="both", expand=True)

        # Navigation
        self.navigation = Navigation(
            self.body,
            self.main_content,
            self.update_title
        )


        # --------------------------------------------------------------------------------------------------------
        # change me back to dashboard
        self.navigation.show_page("dashboard")

    # Update navbar title
    def update_title(self, page_name):
        title = (
            "Vehicle Rental Management System"
            if page_name == "dashboard"
            else ("Manage Vehicles" if page_name == "vehicles" else (
                "Manage Users" if page_name == "users" else (
                    "Rent and Return Vehicle" if page_name == "rent and return" else "Rent History"
                )
            ))
        )

        self.title_label.config(text=title)

    def run(self):
        self.window.mainloop()