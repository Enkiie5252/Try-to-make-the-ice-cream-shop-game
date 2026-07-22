from main import *
from select_flavor import *

selected_container = None

def show_container():
    clear()
    tk.Label(
        icecream_order_frame,
        text="Choose Container",
        font = ("Courier New", 8)
    ).pack(pady=10)

    tk.Button(
        icecream_order_frame,
        text="🥣 Cup",
        command=lambda: selected("cup")
    ).pack(pady=5)

    tk.Button(
        icecream_order_frame,
        text="🍦 Cone",
        command=lambda: selected("cone")
    ).pack(pady=5)

