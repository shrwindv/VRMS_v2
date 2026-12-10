import customtkinter as ctk
from .query import Query
from datetime import date, datetime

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


class History:
    def __init__(self, parent):
        self.parent = parent
        self.qry = Query()

        self.frame = ctk.CTkFrame(self.parent, fg_color="transparent")
        self.frame.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=1.0)

        self.history_table()

    def history_table(self):
        ctk.CTkLabel(
            master=self.frame,
            text="History",
            font=("Segoe UI", 20, "bold"),
            fg_color=PALETTE["bg_app"],
            text_color=PALETTE["text_dark"]
        ).pack(anchor="w", padx=(30, 0), pady=(30, 0))

        ctk.CTkLabel(
            master=self.frame,
            text="Review completed rentals, active bookings, and return dates.",
            font=("Segoe UI", 12),
            text_color=PALETTE["text_muted"]
        ).pack(anchor="w", pady=(2, 0), padx=(30, 0))

        card = ctk.CTkFrame(self.frame, fg_color=PALETTE["card"])
        card.pack(fill="both", expand=True, padx=40, pady=40)
        card.pack_propagate(False)