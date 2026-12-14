import customtkinter as ctk
from .nav import *
from tkinter import messagebox as mbox

class MainContent:
    def __init__(self, user_id, on_logout=None):
        self._userID = user_id
        self._onlogout = on_logout

        self.window = ctk.CTk()
        self.window.title("Vehicle Rental Management System")
        self.window.minsize(1300, 750)
        self.window.configure(bg=PALETTE["bg_app"])
        ctk.set_appearance_mode("light")

        # Top Navigation Bar _________________________________________________________________________________
        self.navbar_frame = ctk.CTkFrame(
            master=self.window,
            height=64,
            fg_color=PALETTE["teal_dark"],
            corner_radius=0
        )
        self.navbar_frame.pack(fill="x")
        self.navbar_frame.pack_propagate(False)

        # Content & Sidebar _________________________________________________________________________________
        self.body = ctk.CTkFrame(self.window, fg_color=PALETTE["bg_app"])
        self.body.pack(fill="both", expand=True)
        self.body.pack_propagate(False)

        self.sidebar_frame = ctk.CTkFrame(
            master=self.body,
            width=200,
            corner_radius=0,
            fg_color=PALETTE["sidebar"]
        )
        self.sidebar_frame.pack(fill="y", side="left")
        self.sidebar_frame.pack_propagate(False)

        self.main_content = ctk.CTkFrame(
            master=self.body,
            fg_color=PALETTE["bg_app"],
            corner_radius=0,
        )
        self.main_content.pack(fill="both", side="right", expand=True)
        self.main_content.pack_propagate(False)


        self.navigation = Navigation(
            self.navbar_frame,
            self.sidebar_frame,
            self.main_content,
            self.getID(),
            on_logout=self.logout,
        )
        self.navigation.show_page("rental")

        self.window.mainloop()

    def logout(self):
        if not mbox.askyesno("Logout", "Are you sure you want to log out?"):
            return
        self._userID = None
        self.window.after(10, self._finish_logout)

    def _finish_logout(self):
        self.window.destroy()
        if callable(self._onlogout):
            self._onlogout()

    def getID(self) -> int:
        return self._userID
        







        # modes = {
        #     '☪️' : 'dark'
        #     '🌤️' : 'light'
        # }
        # current_mode = ctk.get_appearance_mode().lower()
        # self.mode_btn = ctk.CTkSegmentedButton(
        #     self.sidebar_frame,
        #     values=["dark" if current_mode == "light" else "dark"],
        #     fg_color=PALETTE["sidebar"],
        #     command= self.switch_mode,
        #     selected_color=PALETTE["teal_dark"],
        #     unselected_color= PALETTE["sidebar"],
        #     text_color=PALETTE["text_dark"],
        #     unselected_hover_color=PALETTE["teal_hover"]
        # )
        # self.mode_btn.pack(side="left")
        # ctk.CTkButton(
        #     self.sidebar_frame,
        #     text="Light",
        #     command=lambda: self.switch_mode("light")
        # ).pack()
        

    # def switch_mode(self, selected_value:str):
    #     mode = selected_value.lower()
    #     ctk.set_appearance_mode(mode)
    #     self.mode_btn.configure(values=["light" if ctk.get_appearance_mode().lower() == "dark" else "dark"] )