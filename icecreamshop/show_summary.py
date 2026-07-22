from main import *
from select_container import *
from select_flavor import *
from select_topping import *

def show_summary():
    clear()

    tk.Label(
        icecream_order_frame,
        text="""
Container -> {selected_container}
Flavor -> {selected_flavor}
Topping -> {selected_topping}
"""
    ).pack()

    tk.Button(
        icecream_order_frame,
        text="Serve",
        command = serve_order()
    )