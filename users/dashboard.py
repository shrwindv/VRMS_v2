import customtkinter as ctk
from datetime import datetime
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

class Dashboard:
    def __init__(self, parent):
        self.parent = parent
        self.qry = Query()

        self.cards = ctk.CTkFrame(master = self.parent, fg_color = "red")
        self.cards.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=0.5)

        self.table =ctk.CTkFrame(master = self.parent, fg_color = "blue")
        self.table.place(relx=0.0, rely=0.5, relwidth=1.0, relheight=0.5)

    