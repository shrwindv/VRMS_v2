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

class Users:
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
        
        headers = ["First Name", "Last Name", "Username", "Contact", "Address"]
        for col, text in enumerate(headers):
            header_cell = ctk.CTkFrame(master=table_border, fg_color=PALETTE["sidebar"], corner_radius=0, height=42)
            header_cell.grid(row=0, column=col, sticky="nsew", padx=(2 if col == 0 else 0, 2 if col == 4 else 1), pady=(2, 1))
            header_cell.grid_propagate(False)
            ctk.CTkLabel(master=header_cell, text=text, font=("Segoe UI", 12, "bold"), text_color=PALETTE["text_dark"]).pack(expand=True, fill="both", padx=8)

        self.users = self.qry.get_users() or []
        for row, user in enumerate(self.users, start=1):
            row_cell = []
            is_last_row = (row == len(self.users))
            visible_info = user[1:6]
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
                    widget.bind("<Button-1>", lambda e, v=user: self.on_row_click(v)) # submission on
                    widget.bind("<Enter>", lambda e, cells=row_cell: [c.configure(fg_color=PALETTE["sidebar"]) for c in cells])
                    widget.bind("<Leave>", lambda e, cells=row_cell: [c.configure(fg_color=PALETTE["card"]) for c in cells])

    def details(self):
        self.card = ctk.CTkFrame(master = self.v_detail, fg_color=PALETTE["card"], border_color = PALETTE["border"], border_width=0.5, height=900, corner_radius=15)
        self.card.pack(padx=25, pady=25, fill="both")
        self.card.pack_propagate(False)
        
        ctk.CTkLabel(
            master = self.card, text = "Customers Information",
            font=("Segoe UI", 17, "bold"), text_color = PALETTE["text_dark"],
            justify="left", anchor="w"
        ).pack(fill="x", padx=30, pady=30)

        self.user_id = ctk.CTkEntry(master=self.card)
        
        self.fname = self._add_field(self.card, "First Name", "Juan")
        self.lname = self._add_field(self.card, "Last Name", "Dela Cruz")
        self.username = self._add_field(self.card, "Username", "@username123")
        self.contact = self._add_field(self.card, "Contact Number", "09876543212")
        self.address = self._add_field(self.card, "Address", "Brgy. San Juanico, Tac. City, Leyte")

        ctk.CTkLabel(self.card, text="Role", font=("Segoe UI", 11, "bold"), text_color=PALETTE["text_dark"],).pack(anchor="w", padx=24, pady=(4, 3))
        self.role = ctk.CTkOptionMenu(self.card,
            values=["Customer", "Admin"],
            width=234, height=30, corner_radius=6,
            fg_color=PALETTE["border"],
            button_color=PALETTE["teal_hover"],
            button_hover_color=PALETTE["teal_hover"],
            text_color=PALETTE["text_muted"],
            anchor="center",
        )
        self.role.pack()
        
        btn_row = ctk.CTkFrame(self.card, fg_color="transparent")
        btn_row.pack(fill="x", padx=24, pady=(14, 24))
        btn_row.grid_columnconfigure(0, weight=1)
        btn_row.grid_columnconfigure(1, weight=1)

        addBtn = ctk.CTkButton(master = btn_row, text = "Add", fg_color= PALETTE["teal_dark"], hover_color=PALETTE["teal_hover"], command=lambda: self.addUser())
        addBtn.grid(row=1, column=0)

        editBtn = ctk.CTkButton(master = btn_row, text = "Edit", fg_color= "#334155", command=lambda: self.editUser())
        editBtn.grid(row=1, column=1)

        deleteBtn = ctk.CTkButton(master = btn_row, text = "Delete", fg_color= "#be123c", hover_color = "#3f1d24", command=lambda: self.deleteUser())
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

    def addUser(self):
        fname = self.fname.get().strip()
        lname = self.lname.get().strip()
        username = self.username.get().strip()
        contact = self.contact.get().strip()
        address = self.address.get().strip()
        role = self.role.get().strip().lower()

        if not fname or not lname or not username or not contact or not address or not role:
            mbox.showwarning("Missing Fields", "Please fill out all text fields.")
    
        self.qry.add_user(fname, lname, username, contact, address, role)
        self.clear()
        self.table()

    def editUser(self) -> None:
        user_id = self.user_id.get().strip()
        fname = self.fname.get().strip()
        lname = self.lname.get().strip()
        username = self.username.get().strip()
        contact = self.contact.get().strip()
        address = self.address.get().strip()
        role = self.role.get().strip().lower()

        if not fname or not lname or not username or not contact or not address or not role or not user_id:
            mbox.showwarning("Missing Fields", "Please fill out all text fields.")
    
        self.qry.edit_user(user_id, fname, lname, username, contact, address, role)
        self.clear()
        self.table()

    def deleteUser(self) -> None:
        user_id = self.user_id.get().strip()
        if not user_id:
            return
        
        self.qry.delete_user(user_id)
        self.clear()
        self.table()

    def clear(self) -> None:
        self.user_id.delete(0, "end")
        self.fname.delete(0, "end")
        self.lname.delete(0, "end")
        self.username.delete(0, "end")
        self.contact.delete(0, "end")
        self.address.delete(0, "end")
        self.card.focus()

    def on_row_click(self, user_info):
        id, fname, lname, username, contact, address, role, passw = user_info

        self.user_id.delete(0, "end") #remove input
        self.user_id.insert(0, str(id))
        self.fname.delete(0, "end") #remove input
        self.fname.insert(0, str(fname)) # add input
        self.lname.delete(0, "end")
        self.lname.insert(0, str(lname))
        self.username.delete(0, "end")
        self.username.insert(0, str(username))
        self.contact.delete(0, "end")
        self.contact.insert(0, str(contact))
        self.address.delete(0, "end")
        self.address.insert(0, str(address))
        self.role.set(role.capitalize())

