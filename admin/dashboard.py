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

        self.cards = ctk.CTkFrame(master = self.parent, fg_color = "transparent")
        self.cards.place(relx=0.0, rely=0.0, relwidth=1.0, relheight=0.5)

        self.table =ctk.CTkFrame(master = self.parent, fg_color = "transparent")
        self.table.place(relx=0.0, rely=0.5, relwidth=1.0, relheight=0.5)

        self.card_widgets()
        self.table_widgets()

    def card_widgets(self):
        header_row = ctk.CTkFrame(master = self.cards, fg_color="transparent")
        header_row.pack(fill="x", pady=(30, 20))

        ctk.CTkLabel(
            master = header_row,
            text = "Dashboard",
            font = ("Segoe UI", 20, "bold"),
            fg_color = PALETTE["bg_app"],
            text_color=PALETTE["text_dark"]
        ).pack(anchor="w", padx=(30, 0))

        ctk.CTkLabel(
            master = header_row,
            text="Overview of system users, fleet inventory, and active rentals",
            font=("Segoe UI", 12),
            text_color=PALETTE["text_muted"]
        ).pack(anchor="w", pady=(2, 0), padx=(30,0))

        self.kpi_labels = {}
        card_holder = ctk.CTkFrame(
                master = self.cards,
                width=800,
                height=220,
                fg_color=PALETTE["bg_app"],
            )
        card_holder.pack(fill="x", padx=100, side="top")
        card_holder.pack_propagate(False)
        card_holder.grid_columnconfigure((0, 1, 2), weight=1, uniform="cards")

        specs = [
            ("users", "Users", "#0F766E"),
            ("vehicles", "Total No. of Vehicles", "#0284C7"),
            ("unreturned", "Unreturned Vehicle/s", "#D97706"),
        ]

        for i, (key, title, accent_color) in enumerate(specs):
            card = ctk.CTkFrame(
                master=card_holder,
                fg_color=PALETTE["card"],
                border_width=1,
                border_color=PALETTE["text_dark"],
                corner_radius=12,
                height=190,
                width=200,
            )
            card.grid(row=0, column=i, padx=10, pady=10, sticky="n")
            card.pack_propagate(False)

            ctk.CTkFrame(card, height=5, corner_radius=0, fg_color=accent_color).pack(fill="x", side="top")

            count_lbl = ctk.CTkLabel(
                master=card,
                text="0",
                fg_color="transparent",
                text_color=PALETTE["text_dark"],
                font=("Verdana", 38, "bold"),
                justify="center",
            )
            count_lbl.pack(expand=True, pady=(18, 0))
            self.kpi_labels[key] = count_lbl

            ctk.CTkLabel(
                master=card,
                text=title,
                fg_color="transparent",
                text_color=PALETTE["text_dark"],
                font=("Verdana", 10, "bold"),
            ).pack(pady=(0, 14))

        self.refresh_counts()

    def refresh_counts(self):
        counts = {
            "users": self.qry.count_users(),
            "vehicles": self.qry.count_vehicles(),
            "unreturned": self.qry.count_unreturned(),
        }

        for key, lbl in self.kpi_labels.items():
            if lbl.winfo_exists():
                lbl.configure(text=str(counts[key]))

    def table_widgets(self):
        table_frame = ctk.CTkScrollableFrame(master=self.table, fg_color=PALETTE["card"], scrollbar_button_color=PALETTE["card"])
        table_frame.pack(fill="both", expand=True, padx=30, pady=(0, 30))

        self.table_border = ctk.CTkFrame(master=table_frame, fg_color="transparent", border_color=PALETTE["border"], border_width=2)
        self.table_border.pack(expand=True, fill="both", padx=(30, 20), pady=20)
        self.table_border.pack_propagate(False)
        self.table_border.grid_columnconfigure(0, weight=0)
        self.table_border.grid_columnconfigure((1, 2, 3, 4), weight=1)

        self.refresh_table()

    def refresh_table(self):
        for widget in self.table_border.winfo_children():
            widget.destroy()

        history = self.qry.dashboard_tb()

        if not history:
            empty_box = ctk.CTkFrame(
                self.table_border,
                fg_color="transparent",
            )
            empty_box.pack(expand=True, pady=40)

            ctk.CTkLabel(
                empty_box,
                text="No rental records yet",
                font=("Verdana", 12, "bold"),
                text_color="#0f172a",
            ).pack(pady=(0, 4))

            ctk.CTkLabel(
                empty_box,
                text="New vehicle rentals and return schedules will appear here automatically once added.",
                font=("Verdana", 10),
                text_color="#64748b",
            ).pack()
            return

        header = ["#", "Name", "Plate Number - Vehicle", "Rented", "Return Schedule"]
        for col, text in enumerate(header, start=0):
            header_cell = ctk.CTkFrame(master=self.table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=text, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)

        for row, vh in enumerate(history, start=1):
            row_cell = []
            rent_id = vh[0]
            is_last = (row == len(history))
            rent_date = datetime.strptime(str(vh[2])[:10], "%Y-%m-%d").strftime("%b %d, %Y")
            return_date = datetime.strptime(str(vh[3])[:10], "%Y-%m-%d").strftime("%b %d, %Y")
            row_values = [row, vh[0], vh[1], rent_date, return_date]

            for col, info in enumerate(row_values):
                cell = ctk.CTkFrame(
                    master=self.table_border,
                    fg_color=PALETTE["card"],
                    corner_radius=0,
                    height=40,
                    cursor="hand2",
                )
                cell.grid(
                    row=row,
                    column=col,
                    sticky="nsew",
                    padx=(2 if col == 0 else 0, 2 if col == 4 else 1),
                    pady=(0, 2 if is_last else 1),
                )
                cell.grid_propagate(False)
                row_cell.append(cell)

                lbl = ctk.CTkLabel(
                    master=cell,
                    text=str(info) if col != 0 else str(row),
                    font=("Segoe UI", 11),
                    text_color=PALETTE["text_dark"],
                    cursor="hand2",
                )
                lbl.pack(expand=True, fill="both", padx=8)

