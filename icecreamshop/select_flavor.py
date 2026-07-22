from main import *
from select_topping import *

selected_flavor = None

def show_flavor():
    clear()

    tk.Label(
        icecream_order_frame,
        text="Choose Flavor",
        font=("Courier New", 8)
    ).pack(pady=10)

    tk.Button(
        icecream_order_frame,
        text="🍫 Chocolate",
        command=lambda: select_flavor("chocolate")
    ).pack()

    tk.Button(
            icecream_order_frame,
            text="🍓 Strawberry",
            command=lambda: select_flavor("chocolate")
        ).pack()

    tk.Button(
            icecream_order_frame,
            text="🍵 Matcha",
            command=lambda: select_flavor("chocolate")
            ).pack()

    tk.Button(
        icecream_order_frame,
        text="🍦 Vanilla",
        command=lambda: select_flavor("Vanilla")
    ).pack()

def select_flavor(flavor):
    global selected_flavor
    selected_flavor = flavor
    show_topping()