import customtkinter as ctk
from datetime import datetime
from query import Query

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
    def __init__(self, id):
        
        self.window = ctk.CTk()
        self.window.title("Vehicle Rental Management System")
        self.window.minsize(1300, 750)
        self.window.configure(bg=PALETTE["bg_app"])
        ctk.set_appearance_mode("light")

        self.id = id
        self.qry = Query()

        fr = ctk.CTkFrame(
            self.window,
            fg_color=PALETTE["teal_dark"],
            height = 64,
            corner_radius= 0,
        )
        fr.pack(fill="x", expand=True, anchor="n")
        fr.pack_propagate(False)

        ctk.CTkLabel(
            fr,
            text="Vehicle Rental Management System",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=15, side="left", padx=15)

        ctk.CTkButton(
            fr,
            text="Logout",
            fg_color=PALETTE["teal_dark"],
            hover_color=PALETTE["teal_hover"]
        ).pack(side="right")

        r = ctk.CTkFrame(
            self.window,
            fg_color=PALETTE["bg_app"],
            corner_radius=0,
         )
        r.place(relx=0.0, rely=0.085, relwidth=0.5, relheight=0.9)

        l=ctk.CTkFrame(
            self.window,
            fg_color="blue",
            corner_radius=0,
        )
        l.place(rely= 0.085, relx= 0.5, relwidth= 0.5, relheight=0.9)

        v = ctk.CTkFrame(r, fg_color=PALETTE["card"])
        v.pack(fill="both", expand=True, padx=50,pady=50)

        a=ctk.CTkFrame(
            v,
            fg_color=PALETTE["text_dark"],
            width=480, height=250)
        a.pack(pady=(50,10))

        b=ctk.CTkFrame(
            v,
            fg_color=PALETTE["text_muted"],
            width=480, height=150
        )
        b.pack(pady=(20, 40))

        ctk.CTkEntry(
            b,
            text_color="black",
        ).pack()

        self.window.mainloop()

Dashboard(1)


    