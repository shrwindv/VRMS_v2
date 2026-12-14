import customtkinter as ctk
from .query import Query
from datetime import date, datetime
import importlib
import sys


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

        card = ctk.CTkScrollableFrame(self.frame, fg_color=PALETTE["card"], scrollbar_button_color=PALETTE["card"])
        card.pack(fill="both", expand=True, padx=40, pady=40)

        table_border = ctk.CTkFrame(card, fg_color="transparent", border_color=PALETTE["border"], border_width=2)
        table_border.pack(fill="both", padx=(40, 30), pady=30)
        table_border.pack_propagate(False)
        table_border.grid_columnconfigure(0, weight=0)
        table_border.grid_columnconfigure((1,2,3,4), weight=1)
        
        history = self.qry.history() or []
        header = ["#", "Customer", "Vehicle", "Rent Date", "Status"]
        for col, head in enumerate(header, start=0):
            header_cell = ctk.CTkFrame(master=table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=head, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)

        for row, hist in enumerate(history, start=1):
            row_cell = []
            is_last = (row == len(history))
            formatted_date = datetime.strptime(str(hist[2])[:10], "%Y-%m-%d").strftime("%b %d, %Y")
            stat = hist[3].capitalize()
            row_values = [row, hist[0], hist[1], formatted_date, stat]

            for col, info in enumerate(row_values):
                cell = ctk.CTkFrame(
                    master = table_border,
                    fg_color = PALETTE["card"],
                    corner_radius=0,
                    height = 40,
                    cursor="hand2"
                )
                cell.grid(
                    row = row,
                    column = col,
                    sticky = "nsew",
                    padx = (2 if col == 0 else 0, 2 if col == 4 else 1),
                    pady = (0, 2 if is_last else 1),
                )
                cell.grid_propagate(False)
                row_cell.append(cell)

                text_str = str(info).replace("\n", " ")
                display_text = text_str if len(text_str) <= 25 else text_str[:22] + "..."

                lbl = ctk.CTkLabel(
                    master=cell,
                    text=display_text,
                    font=("Segoe UI", 11),
                    text_color=PALETTE["text_dark"],
                    cursor="hand2"
                )
                lbl.pack(expand=True, fill="both", padx=8)



    # def reload_history(self):
    #     cls = type(self)
    #     module = importlib.reload(sys.modules[cls.__module__])
    #     new_cls = getattr(module, cls.__name__)
    #     return new_cls(self.parent)