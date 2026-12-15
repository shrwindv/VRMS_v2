import customtkinter as ctk
from datetime import datetime, timedelta
from .query import Query
from tkinter import messagebox as mbox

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
    def __init__(self, id, on_logout):
        self.window = ctk.CTk()
        self.window.title("Vehicle Rental Management System")
        self.window.minsize(1300, 750)
        self.window.configure(bg=PALETTE["bg_app"])
        ctk.set_appearance_mode("light")

        self.id = id
        self._onlogout = on_logout
        self.qry = Query()
        self.selected_rent_id = None
        self._vehicles_by_id = {}

        navbar = ctk.CTkFrame(self.window, fg_color=PALETTE["teal_dark"], height=64, corner_radius=0)
        navbar.pack(fill="x", expand=True, anchor="n")
        navbar.pack_propagate(False)

        ctk.CTkLabel(navbar, text="Vehicle Rental Management System", font=("Segoe UI", 22, "bold")).pack(pady=15, side="left", padx=30)
        ctk.CTkButton(navbar, text="Logout", fg_color=PALETTE["teal_dark"], hover_color=PALETTE["teal_dark"], command=self.logout).pack(side="right")

        self.vehicle = ctk.CTkFrame(self.window, fg_color=PALETTE["bg_app"], corner_radius=0)
        self.vehicle.place(relx=0.0, rely=0.085, relwidth=0.4, relheight=0.9)

        self.table = ctk.CTkFrame(self.window, fg_color=PALETTE["bg_app"], corner_radius=0)
        self.table.place(rely=0.085, relx=0.4, relwidth=0.6, relheight=0.9)
        self.card = ctk.CTkFrame(self.table, fg_color=PALETTE["card"])
        self.card.pack(fill="both", expand=True, padx=(10, 50), pady=50)
        self.card.pack_propagate(False)

        self.vehicle_id = ctk.CTkLabel(self.vehicle, text="")

        self.show_vehicle()
        self.show_table()

        self.window.mainloop()

    def show_vehicle(self):
        card = ctk.CTkFrame(self.vehicle, fg_color=PALETTE["card"])
        card.pack(fill="both", expand=True, padx=50, pady=50)

        # Created now, packed only after a vehicle is clicked
        self.rent_btn = ctk.CTkButton(
            card,
            text="Rent",
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"],
            command=self.rent,
        )

        ctk.CTkLabel(card, text="Vehicle Details", font=("Segoe UI", 13, "bold")).pack(pady=(24, 0), anchor="w", padx=30)

        self.img_con = ctk.CTkFrame(
            card,
            fg_color="transparent",
            border_color=PALETTE["border"],
            border_width=2,
        )
        self.img_con.pack(pady=(5, 10), fill="both", expand=True, padx=30)

        self.vehicle_img_label = ctk.CTkLabel(
            self.img_con,
            text="No vehicle selected",
            font=("Segoe UI", 12),
            text_color=PALETTE["text_muted"],
        )
        self.vehicle_img_label.pack(expand=True, fill="both", padx=12, pady=12)

        ctk.CTkLabel(card, text="Description:", font=("Segoe UI", 13, "bold")).pack(pady=(14, 0), anchor="w", padx=30)

        self.desc = ctk.CTkFrame(
            card,
            fg_color="transparent",
            border_color=PALETTE["border"],
            border_width=2,
        )
        self.desc.pack(pady=(5, 12), fill="both", expand=True, padx=30)

        self.detail_desc = ctk.CTkLabel(
            self.desc,
            text="",
            font=("Segoe UI", 12),
            text_color=PALETTE["text_dark"],
            wraplength=340,
            justify="left",
        )
        self.detail_desc.pack(expand=True, fill="both", padx=16, pady=12)

    def show_table(self):
        for widget in self.card.winfo_children():
            widget.destroy()

        table_border = ctk.CTkScrollableFrame(self.card, fg_color="transparent", border_color=PALETTE["border"], border_width=2)
        table_border.pack(fill="both", padx=30, pady=30, expand=True)
        table_border.grid_columnconfigure(0, weight=0)
        table_border.grid_columnconfigure((1, 2, 3), weight=1)

        header = ["#", "Plate Number", "Vehicle Name", "Price/day"]
        for col, text in enumerate(header, start=0):
            header_cell = ctk.CTkFrame(master=table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=text, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)

        self.rental_rows = []
        self._vehicles_by_id = {}

        vehiclesToRent = self.qry.get_vehiclesToRent() or []
        for row, vh in enumerate(vehiclesToRent, start=1):
            row_cell = []
            rent_id = vh[0]
            self._vehicles_by_id[rent_id] = vh
            is_last = (row == len(vehiclesToRent))
            row_info = [row, vh[1], vh[2], vh[3]]

            for col, info in enumerate(row_info):
                is_selected = (rent_id == self.selected_rent_id)
                cell = ctk.CTkFrame(
                    master=table_border,
                    fg_color="#95CCDD" if is_selected else PALETTE["card"],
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

    def _on_row_hover(self, rent_id, cells, entering: bool):
        if rent_id == self.selected_rent_id:
            return
        color = PALETTE["sidebar"] if entering else PALETTE["card"]
        for c in cells:
            c.configure(fg_color=color)

    def _parse_price(self, raw_price) -> float:
        if raw_price is None:
            return 0.0
        cleaned = "".join(ch for ch in str(raw_price) if ch.isdigit() or ch == ".")
        return float(cleaned) if cleaned else 0.0

    def rent(self):
        vh = self._vehicles_by_id.get(self.selected_rent_id)
        if not vh:
            return

        plate_no = str(vh[1])
        vehicle_name = str(vh[2])
        rate = self._parse_price(vh[3])
        user_name = "Ayen Joy Palomar (Sample Name)"
 
        for widget in self.card.winfo_children():
            widget.destroy()

        outer = ctk.CTkFrame(
            self.card,
            fg_color=PALETTE["card"],
            border_color=PALETTE["border"],
            border_width=2,
            corner_radius=10,
        )
        outer.pack(fill="both", expand=True, padx=32, pady=32)

        ctk.CTkLabel(
            outer,
            text="Renting Details",
            font=("Segoe UI", 16, "bold"),
            text_color=PALETTE["text_muted"],
        ).pack(anchor="w", padx=28, pady=(24, 14))

        # Top row: User Name & Plate No.
        top_row = ctk.CTkFrame(outer, fg_color="transparent")
        top_row.pack(fill="x", padx=28, pady=(0, 12))

        ctk.CTkLabel(
            top_row,
            text=user_name,
            font=("Segoe UI", 20, "bold"),
            text_color=PALETTE["text_dark"],
        ).pack(side="left")

        ctk.CTkLabel(
            top_row,
            text=f"Plate No.: {plate_no}",
            font=("Segoe UI", 13, "bold"),
            text_color=PALETTE["text_muted"],
        ).pack(side="right")

        ctk.CTkFrame(outer, fg_color=PALETTE["border"], height=2).pack(fill="x", padx=28, pady=(4, 24))

        # Middle row: Vehicle Name & Price / day
        mid_row = ctk.CTkFrame(outer, fg_color="transparent")
        mid_row.pack(fill="x", padx=28, pady=(0, 24))
        mid_row.grid_columnconfigure(0, weight=2)
        mid_row.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(mid_row, text="Vehicle Name", font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).grid(row=0, column=0, sticky="w", pady=(0, 6))
        name_box = ctk.CTkFrame(mid_row, fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2, corner_radius=8, height=44)
        name_box.grid(row=1, column=0, sticky="ew", padx=(0, 18))
        name_box.grid_propagate(False)
        ctk.CTkLabel(name_box, text=vehicle_name, font=("Segoe UI", 13), text_color=PALETTE["text_dark"]).pack(expand=True, padx=12)

        ctk.CTkLabel(mid_row, text="Price", font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).grid(row=0, column=1, sticky="w", pady=(0, 6))
        price_wrap = ctk.CTkFrame(mid_row, fg_color="transparent")
        price_wrap.grid(row=1, column=1, sticky="ew")
        price_box = ctk.CTkFrame(price_wrap, fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2, corner_radius=8, height=44)
        price_box.pack(side="left", fill="x", expand=True)
        price_box.pack_propagate(False)
        ctk.CTkLabel(price_box, text=f"{rate:g}", font=("Segoe UI", 13), text_color=PALETTE["text_dark"]).pack(expand=True, padx=10)
        ctk.CTkLabel(price_wrap, text=" / day", font=("Segoe UI", 12), text_color=PALETTE["text_dark"]).pack(side="left", padx=(8, 0))

        # Bottom dates row: Pick-up Date, Return Date, Total Amount
        bot_row = ctk.CTkFrame(outer, fg_color="transparent")
        bot_row.pack(fill="x", padx=28, pady=(0, 24))
        bot_row.grid_columnconfigure((0, 1), weight=1)
        bot_row.grid_columnconfigure(2, weight=2)

        today_str = datetime.now().strftime("%Y-%m-%d")
        tomorrow_str = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

        ctk.CTkLabel(bot_row, text="Pick-up Date", font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).grid(row=0, column=0, sticky="w", pady=(0, 6))
        pickup_entry = ctk.CTkEntry(bot_row, font=("Segoe UI", 12), text_color=PALETTE["text_dark"], height=44, justify="center")
        pickup_entry.insert(0, today_str)
        pickup_entry.grid(row=1, column=0, sticky="ew", padx=(0, 14))

        ctk.CTkLabel(bot_row, text="Return Date", font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).grid(row=0, column=1, sticky="w", pady=(0, 6))
        return_entry = ctk.CTkEntry(bot_row, font=("Segoe UI", 12), text_color=PALETTE["text_dark"], height=44, justify="center")
        return_entry.insert(0, tomorrow_str)
        return_entry.grid(row=1, column=1, sticky="ew", padx=(0, 14))

        ctk.CTkLabel(bot_row, text="Total Amount:", font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).grid(row=0, column=2, sticky="w", pady=(0, 6))
        total_box = ctk.CTkFrame(bot_row, fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2, corner_radius=8, height=44)
        total_box.grid(row=1, column=2, sticky="ew")
        total_box.grid_propagate(False)
        total_lbl = ctk.CTkLabel(total_box, text=f"{rate:g} (1 day/s)", font=("Segoe UI", 13), text_color=PALETTE["text_dark"])
        total_lbl.pack(expand=True, padx=12)

        def recalc(_event=None):
            try:
                p_dt = datetime.strptime(pickup_entry.get().strip(), "%Y-%m-%d").date()
                r_dt = datetime.strptime(return_entry.get().strip(), "%Y-%m-%d").date()
                days = (r_dt - p_dt).days
                if days < 1:
                    total_lbl.configure(text="Return must be after pick-up", text_color="#b91c1c")
                    return None
                amount = days * rate
                total_lbl.configure(text=f"{amount:g} ({days} day/s)", text_color=PALETTE["text_dark"])
                return p_dt, r_dt, days, amount
            except ValueError:
                total_lbl.configure(text="Use YYYY-MM-DD", text_color="#b91c1c")
                return None

        pickup_entry.bind("<KeyRelease>", recalc)
        return_entry.bind("<KeyRelease>", recalc)
        recalc()

        def on_proceed():
            parsed = recalc()
            if not parsed:
                mbox.showwarning("Invalid Dates", "Please enter valid Pick-up and Return dates (YYYY-MM-DD).")
                return
            p_dt, r_dt, days, amount = parsed
            mbox.showinfo(
                "Rental Details",
                f"Customer: {user_name}\n"
                f"Vehicle: {vehicle_name} ({plate_no})\n"
                f"Pick-up Date: {p_dt}\n"
                f"Return Date: {r_dt} ({days} day/s)\n"
                f"Total Amount: {amount:g}",
            )

        btn_row = ctk.CTkFrame(outer, fg_color="transparent")
        btn_row.pack(side="bottom", anchor="e", padx=28, pady=24)

        ctk.CTkButton(
            btn_row,
            text="Proceed",
            fg_color="#d97373",
            hover_color="#c25959",
            text_color="#1e293b",
            font=("Segoe UI", 13, "bold"),
            width=115,
            height=40,
            command=on_proceed,
        ).pack(side="left", padx=(0, 12))

        ctk.CTkButton(
            btn_row,
            text="Cancel",
            fg_color=PALETTE["card"],
            hover_color=PALETTE["sidebar"],
            border_color=PALETTE["border"],
            border_width=2,
            text_color=PALETTE["text_dark"],
            font=("Segoe UI", 13),
            width=115,
            height=40,
            command=self.show_table,
        ).pack(side="left")
    def logout(self):
        if not mbox.askyesno("Logout", "Are you sure you want to log out?"):
            return

        self.id = None
        self.window.after(50, self._finish_logout)

    def _finish_logout(self):
        self.window.destroy()
        if callable(self._onlogout):
            self._onlogout()

    def on_row_click(self, rent_id, selected_cells=None):
        self.selected_rent_id = rent_id
        for row_rid, cells in getattr(self, "rental_rows", []):
            color = "#95CCDD" if row_rid == rent_id else PALETTE["card"]
            for c in cells:
                c.configure(fg_color=color)

        details = self.qry.get_vhByID(rent_id)
        if details:
            description, file_name = details
            self.detail_desc.configure(text=description or "")
            self.vehicle_id.configure(text=rent_id)
            self.vehicle_img_label.configure(text=file_name or "No file name")

        self.rent_btn.pack(side="bottom", anchor="e", padx=30, pady=(0, 20))