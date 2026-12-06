from pathlib import Path
import customtkinter as ctk
from PIL import Image

class Vehicles:
    def __init__(self, parent, qry):
        self.parent = parent
        self.qry = qry

        self.create_widgets()

    def create_widgets(self):
        self.v_detail = ctk.CTkFrame(master=self.parent, fg_color="red")
        self.v_detail.place(relx=0.0, rely=0.0, relwidth=0.40, relheight=1.0)
        
        self.v_right = ctk.CTkFrame(master=self.parent, fg_color="blue")
        self.v_right.place(relx=0.40, rely=0.0, relwidth=0.60, relheight=1.0)
        self.table()

    def table(self):
        ctk.CTkLabel(
            master=self.v_right,
            text="Pesssste12345566",
        ).pack()
