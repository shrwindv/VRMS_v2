import customtkinter as ctk

PALETTE = {
    "bg_app": "#EEF3F6",
    "sidebar": "#95CCDD",
    "teal_dark": "#0C8BA3",
    "teal_hover": "#097286",
    "card": "#FFFFFF",
    "border": "#CBD5E1",
    "text_dark": "#0F172A",
    "text_muted": "#475569",
    "text_light": "#FFFFFF",
    "danger": "#B91C1C",
    "success": "#15803D",
}

SAMPLE_CUSTOMERS = [
    (1, "Dela Cruz, Juan"),
    (2, "Reyes, Maria"),
    (3, "Santos, Carlo"),
    (4, "Mendoza, Angela"),
    (5, "Bautista, Miguel"),
]


def create_searchable_select(parent, items, placeholder=""):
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
        text_color=PALETTE["text_dark"],
        fg_color=PALETTE["card"],
        border_color=PALETTE["border"],
    )
    entry.grid(row=0, column=0, sticky="ew")

    results_frame = ctk.CTkFrame(
        container,
        fg_color=PALETTE["bg_app"],
        border_color=PALETTE["border"],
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
                hover_color=PALETTE["sidebar"],
                text_color=PALETTE["text_dark"],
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


def build_app():
    ctk.set_appearance_mode("light")

    app = ctk.CTk()
    app.title("VRMS_v2 - Simple SearchableSelect")
    app.geometry("760x360")

    body = ctk.CTkFrame(app, fg_color=PALETTE["bg_app"])
    body.pack(fill="both", expand=True)

    card = ctk.CTkFrame(
        body,
        fg_color=PALETTE["card"],
        border_color=PALETTE["border"],
        border_width=2,
    )
    card.pack(padx=32, pady=32, fill="x")
    card.grid_columnconfigure(0, weight=1)
    card.grid_columnconfigure(1, weight=0)




    ctk.CTkLabel(
        card,
        text="Customer",
        font=("Segoe UI", 12, "bold"),
        text_color=PALETTE["text_dark"],
    ).grid(row=0, column=0, padx=(16, 8), pady=(14, 4), sticky="w")

    customer_select = create_searchable_select(
        card,
        SAMPLE_CUSTOMERS,
        placeholder="Dela Cruz, Juan",
    )

    
    customer_select["widget"].grid(row=1, column=0, padx=(16, 8), pady=(0, 16), sticky="new")

    status_label = ctk.CTkLabel(
        body,
        text="Type a name and click a suggestion, then press Select.",
        font=("Segoe UI", 12),
        text_color=PALETTE["text_muted"],
    )
    status_label.pack(padx=32, anchor="w")

    def on_submit():
        customer_id = customer_select["get_valid_id"]()
        if customer_id is None:
            status_label.configure(
                text="Blocked: pick a matching item from the suggestions.",
                text_color=PALETTE["danger"],
            )
            return

        status_label.configure(
            text=f"Selected customer_id={customer_id} ({customer_select['entry'].get().strip()})",
            text_color=PALETTE["success"],
        )
        customer_select["clear"]()

    ctk.CTkButton(
        card,
        text="Select",
        width=100,
        fg_color=PALETTE["teal_dark"],
        hover_color=PALETTE["teal_hover"],
        text_color=PALETTE["text_light"],
        command=on_submit,
    ).grid(row=1, column=1, padx=(8, 16), pady=(0, 16), sticky="new")

    return app


if __name__ == "__main__":
    main_app = build_app()
    main_app.mainloop()