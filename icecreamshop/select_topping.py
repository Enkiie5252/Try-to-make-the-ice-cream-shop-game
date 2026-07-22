from main import *
from show_summary import *

selected_topping = None

def show_topping():
    clear()

    tk.Label(
        icecream_order_frame,
        text="Choose Topping",
        font=("courier new", 8),
    ).pack(pady=10)

    tk.Button(
        icecream_order_frame,
        text="🍪 Oreo",
        command= lambda: selected_topping
    ).pack()

    tk.Button(
            icecream_order_frame,
            text="🌈 Sprinkles",
            command= lambda: selected_topping
        ).pack()

    tk.Button(
            icecream_order_frame,
            text="🍒 Cherry",
            command= lambda: selected_topping
            ).pack()

def select_topping(topping):
    global selected_topping
    selected_topping = topping
    show_summary()