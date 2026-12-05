import customtkinter as ctk

app = ctk.CTk()
app.geometry("650x260")
app.title("Table Sample")
ctk.set_appearance_mode("light")

table_frame = ctk.CTkFrame(app, fg_color="#FFFFFF", corner_radius=12)
table_frame.pack(fill="both", expand=True, padx=24, pady=24)

headers = ["Plate #", "Vehicle", "Borrower", "Status"]
rows = [
    ["ABC-123", "Toyota Vios", "Juan Dela Cruz", "Unreturned"],
    ["XYZ-987", "Honda Civic", "Maria Santos", "Unreturned"],
    ["LMN-456", "Mitsubishi Xpander", "Pedro Reyes", "Returned"],
]

# Configure equal spacing across columns
for col in range(len(headers)):
    table_frame.grid_columnconfigure(col, weight=1)

# Row 0: Headers
for col, text in enumerate(headers):
    ctk.CTkLabel(
        table_frame,
        text=text,
        font=("Verdana", 11, "bold"),
        text_color="#0F172A",
    ).grid(row=0, column=col, padx=16, pady=(14, 8), sticky="w")

# Rows 1+: Data
for r, row in enumerate(rows, start=1):
    for col, val in enumerate(row):
        ctk.CTkLabel(
            table_frame,
            text=val,
            font=("Verdana", 10),
            text_color="#334155",
        ).grid(row=r, column=col, padx=16, pady=6, sticky="w")

app.mainloop()