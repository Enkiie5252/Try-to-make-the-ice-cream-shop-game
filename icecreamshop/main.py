import tkinter as tk
from random_order import rd_order

window = tk.Tk()
window.title("Ice Cream Shop")
window.geometry("500x600")

greeting = tk.Label(
    window,
    text="⏔⏔⏔ ꒰ ᧔ Welcome To Ice Cream Shop! ᧓ ꒱ ⏔⏔⏔",
    font=("Courier New",8,"bold")
)
greeting.pack(pady=30)

order_frame = tk.Frame(
    window,
    bd = 2,
    relief="solid",
    padx=10,
    pady=10
)
order_frame.pack(fill="x", padx=20, pady=10)

order = tk.Label(
    order_frame,
    text="Customer Order",
    font=("Courier New",8)
)
order.pack(pady=3)

def next_cus():
    randomorder = rd_order()
    cus_order_text = f"""
╭──────────.★..─╮
Hello!
╰─..★.──────────╯
I want -> {randomorder['container']['emoji']} {randomorder['container']['name']}
Flavor -> {randomorder['flavor']['emoji']} {randomorder['flavor']['name']}
Topping -> {randomorder['topping']['emoji']} {randomorder['topping']['name']}"""
    cus_order.config(
        text=cus_order_text,
        font=("Courier New",8)
        )

next_cus_come = tk.Button(
    order_frame,
    text="Next Customer",
    command=next_cus,
    font=("Courier New",8)
)
next_cus_come.pack(pady=3)

cus_order = tk.Label(
    order_frame,
    text=""
)
cus_order.pack(pady=3)

icecream_order_frame = tk.Frame(
    window,
    bd = 2,
    relief="solid",
    padx=10,
    pady=10
)
icecream_order_frame.pack(fill="x", padx=20, pady=10)
#Playing
icecream_order = tk.Label(
    icecream_order_frame,
    text = "Your Ice Cream",
    font = ("Courier New", 8)
)
icecream_order.pack(pady=3)

def clear():
    for widget in icecream_order_frame.winfo_children():
        widget.destroy()

window.mainloop()