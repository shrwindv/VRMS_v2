import customtkinter as ctk
from datetime import date, datetime
from tkinter import messagebox as mbox
from .query import Query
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


class Rental:
    def __init__(self, parent):
        self.parent = parent
        self.qry = Query()

        self.rent_space = ctk.CTkFrame(parent, fg_color="transparent")
        self.rent_space.place(relx=0.0, relwidth=1.0, relheight=0.4)

        self.rentTab()
        self.returnTab()

    def rentTab(self):
        ctk.CTkLabel(
            master=self.rent_space,
            text="Rent or Return",
            font=("Segoe UI", 20, "bold"),
            fg_color=PALETTE["bg_app"],
            text_color=PALETTE["text_dark"]
        ).pack(anchor="w", padx=(30, 0), pady=(30, 0))

        ctk.CTkLabel(
            master=self.rent_space,
            text="Process bookings, log vehicle returns, and track active rentals",
            font=("Segoe UI", 12),
            text_color=PALETTE["text_muted"]
        ).pack(anchor="w", pady=(2, 0), padx=(30, 0))

        rent_frame = ctk.CTkFrame(self.rent_space, fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2)
        rent_frame.pack(padx=40, pady=(40, 20), expand=True, fill="x")
        rent_frame.grid_columnconfigure((0, 1, 2), weight=1)
        rent_frame.grid_columnconfigure(3, weight=0)

        users = self.qry.get_usersToRent()
        vehicles = self.qry.get_vehiclesToRent()
        info = [
            ("Customer", "Dela Cruz,  Juan", users),
            ("Vehicle", "V001 - Toyota Corolla Altis", vehicles),
            ("Date to Return", "YYYY-MM-DD", None),
        ]

        self.rent_inputs = {}

        for i, (lbl, plc, dataset) in enumerate(info):
            ctk.CTkLabel(
                rent_frame,
                text=lbl,
                text_color="black",
                anchor="w",
            ).grid(row=1, column=i, padx=(25, 10), pady=(30, 2), sticky="w")

            if dataset is not None:
                selector = self.create_searchable_select(rent_frame, dataset, placeholder=plc)
                selector["widget"].grid(row=2, column=i, padx=(25, 10), pady=(0, 30), sticky="new")
                self.rent_inputs[lbl] = selector
            else:
                date_entry = ctk.CTkEntry(
                    rent_frame,
                    placeholder_text=plc,
                    text_color="black",
                )
                date_entry.grid(row=2, column=i, padx=(25, 10), pady=(0, 30), sticky="new")
                self.rent_inputs[lbl] = date_entry

        rentBtn = ctk.CTkButton(
            rent_frame,
            text="Rent",
            fg_color=PALETTE["teal_dark"],
            width=150,
            command=self.submit_rent,
        )
        rentBtn.grid(row=1, column=3, rowspan=2, padx=(15, 25), pady=(30, 0))

    def returnTab(self):
        if hasattr(self, "return_space"):
            self.return_space.destroy()

        self.return_space = ctk.CTkFrame(self.parent, fg_color="transparent")
        self.return_space.place(relx=0, rely=0.4, relwidth=1.0, relheight=0.6)

        return_frame = ctk.CTkFrame(self.return_space, fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2)
        return_frame.pack(padx=40, pady=(0, 30), expand=True, fill="both")

        table_border = ctk.CTkScrollableFrame(return_frame,
            fg_color="transparent",
            border_color=PALETTE["teal_dark"],
            border_width=2,
            scrollbar_button_color=PALETTE["card"],
            scrollbar_button_hover_color=PALETTE["teal_dark"]
        )
        table_border.pack(fill="both", expand=True, padx=30, pady=(30, 15))
        table_border.pack_propagate(False)
        table_border.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)

        header = ["#", "Customer Name", "Contact", "Vehicle", "Date to Return"]
        for col, text in enumerate(header, start=0):
            header_cell = ctk.CTkFrame(master=table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=text, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)


        self.selected_rent_id = None
        self.rental_rows = []  # Stores tuples of (rent_id, row_cell)

        unreturned_vh = self.qry.get_unreturnedVH() or []
        for row, vh in enumerate(unreturned_vh, start=1):
            row_cell = []
            rent_id = vh[0]
            is_last = (row == len(unreturned_vh))
            formatted_date = datetime.strptime(str(vh[4])[:10], "%Y-%m-%d").strftime("%b %d, %Y")
            row_values = [row, vh[1], vh[2], vh[3], formatted_date]

            for col, info in enumerate(row_values):
                cell = ctk.CTkFrame(
                    master=table_border,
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

                for widget in (cell, lbl):
                    widget.bind(
                        "<Button-1>",
                        lambda e, rid=rent_id, cells=row_cell: self.on_row_click(rid, cells),
                    )
                    widget.bind(
                        "<Enter>",
                        lambda e, rid=rent_id, cells=row_cell: self._on_row_hover(rid, cells, entering=True),
                    )
                    widget.bind(
                        "<Leave>",
                        lambda e, rid=rent_id, cells=row_cell: self._on_row_hover(rid, cells, entering=False),
                    )

            self.rental_rows.append((rent_id, row_cell))

        returnBtn = ctk.CTkButton(
            return_frame,
            text="Return",
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"],
            width=150,
            command=self.updating_rental,
        )
        returnBtn.pack(pady=(0, 20), anchor="e", padx=30)

    #-----------------------------------------------------------------------------------------------#

    def create_searchable_select(self, parent, items, placeholder=""):
        # Expects items as [(id, "Display Label"), ...]
        state = {
            "items": items,
            "label_to_id": {label: item_id for item_id, label in items},
            "selected_id": None,
            "buttons": [],
        }

        container = ctk.CTkFrame(parent, fg_color="transparent")
        container.grid_columnconfigure(0, weight=1)

        entry = ctk.CTkEntry(
            container,
            placeholder_text=placeholder,
            text_color="black",
            fg_color="#FFFFFF",
            border_color="#CBD5E1",
        )
        entry.grid(row=0, column=0, sticky="ew")

        results_frame = ctk.CTkFrame(
            container,
            fg_color="#EEF3F6",
            border_color="#CBD5E1",
            border_width=1,
        )

        def choose_item(item_id, label):
            state["selected_id"] = item_id
            entry.delete(0, "end")
            entry.insert(0, label)
            results_frame.grid_remove()

        def on_type(_event=None):
            typed = entry.get().strip()
            query = typed.lower()

            matched_id = state["label_to_id"].get(typed)
            state["selected_id"] = matched_id if matched_id == state["selected_id"] else None

            for btn in state["buttons"]:
                btn.destroy()
            state["buttons"].clear()

            if not query:
                results_frame.grid_remove()
                return

            matches = [
                (item_id, label)
                for item_id, label in state["items"]
                if query in label.lower()
            ][:5]

            if not matches:
                results_frame.grid_remove()
                return

            for idx, (item_id, label) in enumerate(matches):
                btn = ctk.CTkButton(
                    results_frame,
                    text=label,
                    anchor="w",
                    fg_color="transparent",
                    hover_color="#95CCDD",
                    text_color="black",
                    height=28,
                    command=lambda i=item_id, l=label: choose_item(i, l),
                )
                btn.grid(row=idx, column=0, sticky="ew", padx=4, pady=1)
                state["buttons"].append(btn)

            results_frame.grid(row=1, column=0, sticky="ew", pady=(2, 0))

        def get_valid_id():
            typed = entry.get().strip()
            selected_id = state["selected_id"]
            if selected_id is not None and state["label_to_id"].get(typed) == selected_id:
                return selected_id
            return None

        def clear_input():
            state["selected_id"] = None
            entry.delete(0, "end")
            results_frame.grid_remove()

        entry.bind("<KeyRelease>", on_type)

        return {
            "widget": container,
            "entry": entry,
            "get_valid_id": get_valid_id,
            "clear": clear_input,
        }

    def submit_rent(self):
        user_id = self.rent_inputs["Customer"]["get_valid_id"]()
        vehicle_id = self.rent_inputs["Vehicle"]["get_valid_id"]()
        raw_date = self.rent_inputs["Date to Return"].get().strip()

        if user_id is None or vehicle_id is None:
            mbox.showwarning("Invalid customer or vehicle selection.")
            return

        try:
            return_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
        except ValueError:
            mbox.showwarning("Date must be in YYYY-MM-DD format.")
            return

        if return_date <= date.today():
            mbox.showwarning("Return date cannot be today or a past date.")
            return
        self.qry.add_rental(user_id, vehicle_id, date.today(), return_date.strftime("%Y-%m-%d"))
        self.rent_inputs["Customer"]["clear"]()
        self.rent_inputs["Vehicle"]["clear"]()
        self.rent_inputs["Date to Return"].delete(0, "end")
        reloaded = self.reload_rental()
        return reloaded

    def _on_row_hover(self, rent_id, cells, entering):
        if rent_id == self.selected_rent_id:
            return
        target_color = PALETTE["sidebar"] if entering else PALETTE["card"]
        for c in cells:
            c.configure(fg_color=target_color)

    def on_row_click(self, rent_id, selected_cells=None):
        self.selected_rent_id = rent_id
        for row_rid, cells in getattr(self, "rental_rows", []):
            color = "#95CCDD" if row_rid == rent_id else PALETTE["card"]
            for c in cells:
                c.configure(fg_color=color)

    def updating_rental(self):
        if self.selected_rent_id is None:
            mbox.showwarning("Please select a rental row first.")
            return

        self.qry.return_rental(self.selected_rent_id, date.today().strftime("%Y-%m-%d"))

        self.selected_rent_id = None
        reloaded = self.reload_rental()
        return reloaded

    def reload_rental(self):
        cls = type(self)
        module = importlib.reload(sys.modules[cls.__module__])
        new_cls = getattr(module, cls.__name__)
        return new_cls(self.parent)