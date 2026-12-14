import importlib
import sys
import customtkinter as ctk
from .query import Query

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

class Navigation:
    def __init__(self, navbar, sidebar, content, user_id, on_logout=None):
        self.qry = Query()
        self.buttons = []
        self.navbar_frame = navbar
        self.sidebar = sidebar
        self.main_content = content
        self.on_logout = on_logout

        self.current_page = None
        self.title_label = None
        self.user_id = user_id


        # Always bind F5; check inside the lambda if a page is active
        self.main_content.winfo_toplevel().bind(
            "<F5>",
            lambda e: self.show_page(self.current_page_name) if self.current_page_name else None
        )


        self.title = self.update_title("dashboard")
        self.navbar()
        self.create_sidebar()


    def navbar(self):
        self.user = self.qry.get_user_by_id(self.user_id)
        self.title_label = ctk.CTkLabel(
            master=self.navbar_frame,
            text=self.title,
            font=("Segoe UI", 22, "bold"),
            bg_color=PALETTE["teal_dark"],
        )
        self.title_label.pack(side="left", padx=40, pady=10)

        ctk.CTkLabel(
            master=self.navbar_frame,
            text=f"Welcome {self.user[2].capitalize()} ({self.user[6].capitalize()})",
            font=("Segoe UI", 14, "bold"),
            bg_color=PALETTE["teal_dark"],
        ).pack(side="right", padx=40)

    def create_sidebar(self):
        buttons = [
            ("⊞  Dashboard", "dashboard"),
            ("🚗 Vehicles", "vehicles"),
            ("👥 Customers", "customer"),
            ("📋 Rent & Return", "rental"),
            ("🕒 History", "history")
        ]

        ctk.CTkFrame(master=self.sidebar, fg_color=PALETTE["sidebar"], height=70).pack()

        for text, page in buttons:
            button = ctk.CTkButton(
                master=self.sidebar,
                text=text,
                font=("Segoe UI", 12),
                corner_radius=50,
                fg_color=PALETTE["sidebar"],
                text_color=PALETTE["text_dark"],
                command=lambda p=page: self.show_page(p),
                anchor="w",
            )
            button.pack(pady=15)
            self.buttons.append((button, page))

        
        # Logout button at bottom
        ctk.CTkButton(
            master=self.sidebar,
            text="Logout",
            font=("Segoe UI", 11, "bold"),
            fg_color=PALETTE["card"],
            hover_color=PALETTE["bg_app"],
            text_color=PALETTE["teal_dark"],
            border_color=PALETTE["teal_dark"],
            border_width=1.5,
            corner_radius=8,
            height=34,
            width=120,
            command=self.logout,
        ).pack(side="bottom", pady=28)


    def show_page(self, page_name):
        self.current_page = page_name

        # Update navbar title
        self.title = self.update_title(page_name)

        # Update sidebar buttons
        for button, page in self.buttons:
            is_active = page == page_name
            button.configure(
                fg_color=PALETTE["teal_dark"] if is_active else PALETTE["sidebar"],
            )
            button.pack_configure(pady=15)

        # Clear previous content
        for widget in self.main_content.winfo_children():
            widget.destroy()

        # Display selected page
        if page_name == "dashboard":
            if "admin.dashboard" in sys.modules:
                importlib.reload(sys.modules["admin.dashboard"])
            from .dashboard import Dashboard
            Dashboard(self.main_content)

        elif page_name == "vehicles":
            if "admin.vehicles" in sys.modules:
                importlib.reload(sys.modules["admin.vehicles"])
            from .vehicles import Vehicles
            self.current_page = Vehicles(self.main_content)

        if page_name == "customer":
            if "admin.users" in sys.modules:
                importlib.reload(sys.modules["admin.users"])
            from .users import Users
            Users(self.main_content)

        elif page_name == "rental":
            if "admin.rental" in sys.modules:
                importlib.reload(sys.modules["admin.rental"])
            from .rental import Rental
            Rental(self.main_content)

        elif page_name == "history":
            if "admin.history" in sys.modules:
                importlib.reload(sys.modules["admin.history"])
            from .history import History
            History(self.main_content)

    def update_title(self, page_name):
        titles = {
            "dashboard": "Vehicle Rental Management System",
            "vehicles": "Manage Vehicles",
            "users": "Manage Users",
            "rental": "Rent and Return Vehicle",
            "history": "Rent History",
        }
        new_title = titles.get(page_name.lower(), "Vehicle Rental Management System")
        self.title = new_title
        if self.title_label is not None:
            self.title_label.configure(text=new_title)
        return new_title

    def logout(self):
        self.user_id = None
        if callable(self.on_logout):
            self.on_logout()