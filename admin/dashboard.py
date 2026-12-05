
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from datetime import datetime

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

    def __init__(self, parent, qry):
        self.parent = parent
        self.qry = qry

        scrollable_dashboard = ctk.CTkScrollableFrame(
            master=self.parent,
            fg_color=PALETTE["bg_app"]
        )
        scrollable_dashboard.pack(fill="both", expand=True)

        header_row = ctk.CTkFrame(
            master = scrollable_dashboard,
            fg_color="transparent"
        )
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

        self.cards(scrollable_dashboard)
        self.table(scrollable_dashboard)

    def cards(self, scrollable_dashboard):
        self.kpi_labels = {}  # clear old references if rebuilding the dashboard
        card_holder = ctk.CTkFrame(
                master=scrollable_dashboard,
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

            ctk.CTkFrame(card, height=5, corner_radius=0, fg_color=accent_color).pack(
                fill="x", side="top"
            )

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

    def table(self, scrollable_dashboard):
        self.table_frame = ctk.CTkFrame(
            master=scrollable_dashboard,
            fg_color=PALETTE["card"],
            corner_radius=12,
        )
        self.table_frame.pack(fill="both", expand=True, padx=24, pady=24, ipadx=100)

        self.refresh_table()

    def refresh_counts(self):
        counts = {
            "users": self.qry.count_users(),
            "vehicles": self.qry.count_vehicles(),
            "unreturned": self.qry.count_unreturned(),
        }

        for key, lbl in self.kpi_labels.items():
            if lbl.winfo_exists():
                lbl.configure(text=str(counts[key]))

    def refresh_table(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        history = self.qry.dashboard_tb()

        # Show empty state if there are no records
        if not history:
            empty_box = ctk.CTkFrame(
                self.table_frame,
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

        # Otherwise, build the bordered table
        header = ["#", "Name", "Vehicle - Plate Number", "Rented", "Return Schedule"]
        for col in range(len(header)):
            self.table_frame.grid_columnconfigure(col, weight=1)

        for col, text in enumerate(header):
            cell = ctk.CTkFrame(
                self.table_frame,
                fg_color="#f1f5f9",
                border_width=1,
                border_color="#cbd5e1",
                corner_radius=0,
            )
            cell.grid(row=0, column=col, sticky="nsew")
            ctk.CTkLabel(
                cell,
                text=text,
                font=("Verdana", 10, "bold"),
                text_color="#0f172a",
            ).pack(padx=16, pady=8, anchor="w")

        rows = []
        for i, item in enumerate(history, start=1):
            if item[9]:
                rent = datetime.strptime(str(item[9]).split(" ")[0], "%Y-%m-%d").strftime("%b %d, %Y")
            else:
                rent = "N/A"

            if item[10]:
                retrn = datetime.strptime(str(item[10]).split(" ")[0], "%Y-%m-%d").strftime("%b %d, %Y")
            else:
                retrn = "Pending"
            rows.append([
                i,
                f"{item[1]} {item[3]}",
                f"{item[6]} - {item[5]}",
                rent,
                retrn,
            ])

        for r, row in enumerate(rows, start=1):
            for col, val in enumerate(row):
                cell = ctk.CTkFrame(
                    self.table_frame,
                    fg_color="transparent",
                    border_width=1,
                    border_color="#cbd5e1",
                    corner_radius=0,
                )
                cell.grid(row=r, column=col, sticky="nsew")
                ctk.CTkLabel(
                    cell,
                    text=str(val),
                    font=("Verdana", 10),
                    text_color="#334155",
                ).pack(padx=16, pady=6, anchor="w")
