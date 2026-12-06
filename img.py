from pathlib import Path
import customtkinter as ctk
from PIL import Image

# Initialize the app
ctk.set_appearance_mode("light")
app = ctk.CTk()
app.geometry("500x450")
app.title("VRS Image Test")

# 1. Create a CTkFrame
card_frame = ctk.CTkFrame(
    app,
    fg_color="#FFFFFF",
    width=350,
    height=350,
    corner_radius=12
)
card_frame.pack(pady=40, padx=40)
card_frame.pack_propagate(False)

# Title inside the frame
title_label = ctk.CTkLabel(
    card_frame,
    text="Vehicle Detail",
    text_color="#373D3F",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=(20, 10))

# 2. Load img/icon/vrs.png relative to this script
base_dir = Path(__file__).resolve().parent
img_path = base_dir / "img" / "icon" / "vrs.png"

pil_img = Image.open(img_path)
orig_w, orig_h = pil_img.size

target_width = 200
target_height = int(target_width * (orig_h / orig_w))

vrs_ctk_img = ctk.CTkImage(
    light_image=pil_img,
    dark_image=pil_img,
    size=(target_width, target_height)
)

# 3. Display the image in a CTkLabel inside the frame
image_label = ctk.CTkLabel(
    card_frame,
    image=vrs_ctk_img,
    text=""
)
image_label.pack(pady=10, expand=True)

app.mainloop()
