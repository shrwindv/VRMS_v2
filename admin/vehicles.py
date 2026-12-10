from pathlib import Path
import customtkinter as ctk
from tkinter import ttk
from PIL import Image
import os
from tkinter import filedialog
from tkinter import messagebox as mbox
from .query import Query

# App Palletes
PALETTE = {
    "bg_app": ("#eaf3f6", "#0f172a"),
    "sidebar": ("#dceef3", "#13222b"),
    "card": ("#ffffff", "#1e293b"),
    "border": ("#d5e2e7", "#334155"),
    "text_dark": ("#4d4e4f", "#f1f5f9"),
    "text_muted": ("#64748b", "#94a3b8"),
    "teal_dark": ("#0b6e78", "#0e7490"),
    "teal_hover": ("#095860", "#155e75"),
}

class Vehicles:
    def __init__(self, parent):
        self.parent = parent
        self.qry = Query()

        self.v_detail = ctk.CTkFrame(master=self.parent, fg_color="transparent")
        self.v_detail.place(relx=0.0, rely=0.0, relwidth=0.3, relheight=1.0)
        
        self.v_table = ctk.CTkFrame(master=self.parent, fg_color="transparent")
        self.v_table.place(relx=0.28, rely=0.023, relwidth=0.7, relheight=0.978)

        self.details()
        self.table()

    def table(self):
        if hasattr(self, "table_card"):
            self.table_card.destroy()

        self.table_card = ctk.CTkScrollableFrame(master = self.v_table, fg_color=PALETTE["card"], border_color = PALETTE["border"], scrollbar_button_color=PALETTE["card"], scrollbar_button_hover_color=PALETTE["teal_hover"], border_width=0.5, height=900, corner_radius=15)
        self.table_card.pack(padx=25, pady=(10, 25), fill="both", expand=True)

        table_border = ctk.CTkFrame(master=self.table_card, fg_color=PALETTE["border"], border_color=PALETTE["teal_dark"], corner_radius=8)
        table_border.pack(fill="both", expand=True, padx=10, pady=10)
        table_border.grid_columnconfigure((0, 1, 2, 3, 4), weight=1, uniform="col")
        
        headers = ["Plate Number", "Vehicle Name", "Price", "Image", "Description"]
        for col, text in enumerate(headers):
            header_cell = ctk.CTkFrame(master=table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=text, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)

        self.vehicles = self.qry.get_vehicles() or [] 
        
        for row, vehicle in enumerate(self.vehicles, start=1):
            row_cell = []
            is_last_row = (row == len(self.vehicles))
            visible_info = vehicle[1:6]
            for col, info in enumerate(visible_info):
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
                    pady = (0, 2 if is_last_row else 1),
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

                for widget in (cell, lbl):
                    widget.bind("<Button-1>", lambda e, v=vehicle: self.on_row_click(v)) # submission on 
                    widget.bind("<Enter>", lambda e, cells=row_cell: [c.configure(fg_color=PALETTE["sidebar"]) for c in cells])
                    widget.bind("<Leave>", lambda e, cells=row_cell: [c.configure(fg_color=PALETTE["card"]) for c in cells])

    def details(self):
        self.card = ctk.CTkFrame(master = self.v_detail, fg_color=PALETTE["card"], border_color = PALETTE["border"], border_width=0.5, height=900, corner_radius=15)
        self.card.pack(padx=25, pady=25, fill="both")
        self.card.pack_propagate(False)
        
        ctk.CTkLabel(
            master = self.card, text = "Vehicle Details",
            font=("Segoe UI", 17, "bold"), text_color = PALETTE["text_dark"],
            justify="left", anchor="w"
        ).pack(fill="x", padx=30, pady=30)

        self.vehicle_id = ctk.CTkEntry(master=self.card)
        
        self.plate = self._add_field(self.card, "Plate Number", "ABC123")
        self.name = self._add_field(self.card, "Vehicle Name", "Toyota")
        self.price = self._add_field(self.card, "Vehicle Price", "9000")
        
        ctk.CTkLabel(self.card, text="Select Image File", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]).pack(anchor="w", padx=24, pady=(4, 3))
        self.img_btn = ctk.CTkButton(master=self.card, text="Select a file", fg_color=PALETTE["card"], text_color=PALETTE["text_muted"], border_color=PALETTE["border"], border_width=2, width=395, height=35, command=lambda: self.select_image())
        self.img_btn.pack(fill="x", padx=24, pady=(0, 10))

        ctk.CTkLabel(self.card, text="Description", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"]).pack(anchor="w", padx=24, pady=(4, 3))
        self.desc = ctk.CTkTextbox(master = self.card, width=350, height=100, wrap="word", fg_color=PALETTE["card"], border_color=PALETTE["border"], border_width=2)
        self.desc.pack(fill="x", padx=24, pady=(0, 8))
        
        btn_row = ctk.CTkFrame(self.card, fg_color="transparent")
        btn_row.pack(fill="x", padx=24, pady=(14, 24))
        btn_row.grid_columnconfigure(0, weight=1)
        btn_row.grid_columnconfigure(1, weight=1)

        addBtn = ctk.CTkButton(master = btn_row, text = "Add", fg_color= PALETTE["teal_dark"], hover_color=PALETTE["teal_hover"], command=lambda: self.addVehicle())
        addBtn.grid(row=1, column=0)

        editBtn = ctk.CTkButton(master = btn_row, text = "Edit", fg_color= "#334155", command=lambda: self.editVehicle())
        editBtn.grid(row=1, column=1)

        deleteBtn = ctk.CTkButton(master = btn_row, text = "Delete", fg_color= "#be123c", hover_color = "#3f1d24", command=lambda: self.deleteVehicle())
        deleteBtn.grid(row=2, column=0)

        clearBtn = ctk.CTkButton(master = btn_row, text = "Clear", fg_color= PALETTE["card"], border_color = PALETTE["border"], border_width = 2, text_color = PALETTE["text_dark"], command=lambda: self.clear())
        clearBtn.grid(row=2, column=1)
    
    def _add_field(self, parent, label_text, placeholder) -> None:
        ctk.CTkLabel(
            parent,
            text=label_text,
            font=("Segoe UI", 11, "bold"),
            text_color=PALETTE["text_dark"],
        ).pack(anchor="w", padx=24, pady=(4, 3))

        entry = ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            placeholder_text_color=PALETTE["text_muted"],
            font=("Segoe UI", 11),
            fg_color=PALETTE["card"],
            text_color=PALETTE["text_dark"],
            border_color=PALETTE["border"],
            border_width=1.2,
            corner_radius=8,
            height=36,
        )
        entry.pack(fill="x", padx=24, pady=(0, 8))
        return entry

    def select_image(self):
        filepath = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=(("Image files", "*.png *.jpg *.jpeg *.webp"), ("All files", "*.*"))
        )
        if filepath:
            self.selected_filepath = filepath
            filename = os.path.basename(filepath)
            
            self.img_btn.configure(text=filename)

    def addVehicle(self):
        id = self.vehicle_id.get().strip()
        plate = self.plate.get().strip()
        name = self.name.get().strip()
        price = self.price.get().strip()
        desc = self.desc.get("1.0", "end-1c").strip()
        img = self.img_btn.cget("text").strip()

        if id:
            mbox.showwarning("Error Adding", "Clear the update's entry first.")
            return

        if not plate or not name or not price or not desc:
            mbox.showwarning("Missing Fields", "Please fill out all text fields.")

        if not img or img == "Select a file":
            mbox.showwarning("Missing Image", "Please select an image file.")
            return
    
        self.qry.add_vehicle(plate, name, price, desc, img)
        self.clear()
        self.table()

    def editVehicle(self):
        v_id = self.vehicle_id.get().strip()
        plate = self.plate.get().strip()
        name = self.name.get().strip()
        price = self.price.get().strip()
        desc = self.desc.get("1.0", "end-1c").strip()
        img = self.img_btn.cget("text").strip()

        if not plate or not name or not price or not desc or not v_id:
            mbox.showwarning("Missing Fields", "Please fill out all text fields.")

        if not img or img == "Select a file":
            mbox.showwarning("Missing Image", "Please select an image file.")
            return
        self.qry.edit_vehicle(v_id, plate, name, price, desc, img)
        self.clear()
        self.table()

    def deleteVehicle(self) -> None:
        v_id = self.vehicle_id.get().strip()
        if not v_id:
            return
        
        self.qry.delete_vehicle(v_id)
        self.clear()
        self.table()

    def clear(self) -> None:
        self.vehicle_id.delete(0, "end")
        self.plate.delete(0, "end")
        self.name.delete(0, "end")
        self.price.delete(0, "end")
        self.desc.delete("1.0", "end")
        self.img_btn.configure(text="Select a file")
        self.selected_filepath = None
        self.card.focus()

    def on_row_click(self, vehicle):
        id, plate_val, name_val, price_val, img_val, desc_val = vehicle

        self.vehicle_id.delete(0, "end") #remove input
        self.vehicle_id.insert(0, str(id))
        self.plate.delete(0, "end") #remove input
        self.plate.insert(0, str(plate_val)) # add input
        self.name.delete(0, "end")
        self.name.insert(0, str(name_val))
        self.price.delete(0, "end")
        self.price.insert(0, str(price_val))

        #img
        img_name = os.path.basename(str(img_val)) if img_val else "Select a file"
        self.img_btn.configure(text=img_name)
        self.selected_filepath = str(img_val) if img_val else None

        self.desc.delete("1.0", "end")
        self.desc.insert("1.0", str(desc_val))
