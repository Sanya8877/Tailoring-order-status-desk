
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ---------------- APPLICATION SETTINGS ----------------

root = tk.Tk()
root.title("Tailoring Order Status Desk")
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg="#eef2f7")

STAGES = [
    "Order Received",
    "Stitching in Progress",
    "Ready for Delivery"
]

orders = [
    {
        "id": 1,
        "customer": "Priya",
        "item": "Blouse",
        "due": "15-11-2026",
        "stage": 0
    },
    {
        "id": 2,
        "customer": "Lakshmi",
        "item": "Chudidar",
        "due": "16-11-2026",
        "stage": 1
    },
    {
        "id": 3,
        "customer": "Anitha",
        "item": "Saree Blouse",
        "due": "18-11-2026",
        "stage": 2
    }
]

next_id = 4
current_filter = "All"

# ---------------- COLORS ----------------

BG = "#eef2f7"
DARK = "#172554"
BLUE = "#2563eb"
GREEN = "#15803d"
ORANGE = "#d97706"
RED = "#dc2626"
WHITE = "#ffffff"

# ---------------- HEADER ----------------

header = tk.Frame(root, bg=DARK, height=100)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="TAILORING ORDER STATUS DESK",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=DARK
).pack(pady=(22, 5))

tk.Label(
    header,
    text="Manage customer orders and track tailoring progress",
    font=("Arial", 10),
    fg="#bfdbfe",
    bg=DARK
).pack()

# ---------------- MAIN LAYOUT ----------------

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=20, pady=20)

# ---------------- ADD ORDER PANEL ----------------

form = tk.LabelFrame(
    main,
    text=" ADD NEW ORDER ",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=DARK,
    padx=15,
    pady=12
)
form.pack(fill="x", pady=(0, 15))

tk.Label(
    form, text="Customer Name",
    bg=WHITE, font=("Arial", 10, "bold")
).grid(row=0, column=0, padx=10, pady=5, sticky="w")

customer_entry = ttk.Entry(form, width=23)
customer_entry.grid(row=1, column=0, padx=10, pady=5)

tk.Label(
    form, text="Clothing Item",
    bg=WHITE, font=("Arial", 10, "bold")
).grid(row=0, column=1, padx=10, pady=5, sticky="w")

item_entry = ttk.Entry(form, width=23)
item_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(
    form, text="Delivery Date (DD-MM-YYYY)",
    bg=WHITE, font=("Arial", 10, "bold")
).grid(row=0, column=2, padx=10, pady=5, sticky="w")

due_entry = ttk.Entry(form, width=23)
due_entry.grid(row=1, column=2, padx=10, pady=5)

# ---------------- FILTER TABS ----------------

filter_frame = tk.Frame(main, bg=BG)
filter_frame.pack(fill="x", pady=8)

tk.Label(
    filter_frame,
    text="FILTER ORDERS:",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=DARK
).pack(side="left", padx=(0, 15))

# ---------------- ORDER TABLE ----------------

table_frame = tk.LabelFrame(
    main,
    text=" CUSTOMER ORDERS ",
    font=("Arial", 12, "bold"),
    bg=WHITE,
    fg=DARK,
    padx=12,
    pady=12
)
table_frame.pack(fill="both", expand=True)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground="#1e293b",
    rowheight=38,
    font=("Arial", 10),
    fieldbackground=WHITE
)

style.configure(
    "Treeview.Heading",
    background=DARK,
    foreground=WHITE,
    font=("Arial", 10, "bold"),
    padding=10
)

style.map(
    "Treeview",
    background=[("selected", "#bfdbfe")],
    foreground=[("selected", DARK)]
)

columns = ("ID", "Customer", "Clothing", "Delivery", "Status")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=8
)

for col in columns:
    tree.heading(col, text=col)

tree.column("ID", width=60, anchor="center")
tree.column("Customer", width=180)
tree.column("Clothing", width=180)
tree.column("Delivery", width=160, anchor="center")
tree.column("Status", width=250)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

tree.tag_configure("received", foreground=BLUE)
tree.tag_configure("progress", foreground=ORANGE)
tree.tag_configure("ready", foreground=GREEN)

# ---------------- FUNCTIONS ----------------

def refresh_orders():
    tree.delete(*tree.get_children())

    for order in orders:

        stage = order["stage"]
        status = STAGES[stage]

        if current_filter == "Received" and stage != 0:
            continue

        if current_filter == "In Progress" and stage != 1:
            continue

        if current_filter == "Ready" and stage != 2:
            continue

        tags = ["received", "progress", "ready"]

        tree.insert(
            "",
            "end",
            iid=str(order["id"]),
            values=(
                order["id"],
                order["customer"],
                order["item"],
                order["due"],
                status
            ),
            tags=(tags[stage],)
        )

    update_summary()


def update_summary():
    received = sum(1 for o in orders if o["stage"] == 0)
    progress = sum(1 for o in orders if o["stage"] == 1)
    ready = sum(1 for o in orders if o["stage"] == 2)

    summary.config(
        text=(
            f"Total Orders: {len(orders)}     "
            f"Received: {received}     "
            f"In Progress: {progress}     "
            f"Ready: {ready}"
        )
    )


def add_order():
    global next_id

    customer = customer_entry.get().strip()
    item = item_entry.get().strip()
    due = due_entry.get().strip()

    if not customer or not item or not due:
        messagebox.showwarning(
            "Missing Details",
            "Please fill in all three fields."
        )
        return

    try:
        datetime.strptime(due, "%d-%m-%Y")
    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Enter the date in DD-MM-YYYY format."
        )
        return

    orders.append({
        "id": next_id,
        "customer": customer,
        "item": item,
        "due": due,
        "stage": 0
    })

    next_id += 1

    customer_entry.delete(0, tk.END)
    item_entry.delete(0, tk.END)
    due_entry.delete(0, tk.END)

    refresh_orders()

    messagebox.showinfo(
        "Success",
        "New tailoring order added successfully!"
    )


def change_stage(direction):
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select Order",
            "Please select a customer order first."
        )
        return

    order_id = int(selected[0])

    for order in orders:
        if order["id"] == order_id:

            new_stage = order["stage"] + direction

            if 0 <= new_stage < len(STAGES):
                order["stage"] = new_stage
                refresh_orders()
                tree.selection_set(str(order_id))
                messagebox.showinfo(
                    "Status Updated",
                    f"Order moved to: {STAGES[new_stage]}"
                )
            else:
                messagebox.showinfo(
                    "No Change",
                    "This order cannot move further in that direction."
                )
            return


def delete_order():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Select Order",
            "Please select an order to delete."
        )
        return

    order_id = int(selected[0])

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this order?"
    )

    if confirm:
        orders[:] = [
            order for order in orders
            if order["id"] != order_id
        ]
        refresh_orders()


def set_filter(value):
    global current_filter
    current_filter = value
    refresh_orders()


# ---------------- FILTER BUTTONS ----------------

for name in ["All", "Received", "In Progress", "Ready"]:
    tk.Button(
        filter_frame,
        text=name,
        bg=BLUE if name == "All" else "#dbeafe",
        fg=WHITE if name == "All" else DARK,
        font=("Arial", 9, "bold"),
        relief="flat",
        padx=13,
        pady=7,
        command=lambda v=name: set_filter(v)
    ).pack(side="left", padx=4)

# ---------------- ACTION BUTTONS ----------------

actions = tk.Frame(main, bg=BG)
actions.pack(fill="x", pady=15)

tk.Button(
    actions,
    text="+ ADD ORDER",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    padx=15,
    pady=10,
    relief="flat",
    command=add_order
).pack(side="left", padx=5)

tk.Button(
    actions,
    text="← PREVIOUS STAGE",
    bg=ORANGE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    padx=12,
    pady=10,
    relief="flat",
    command=lambda: change_stage(-1)
).pack(side="left", padx=5)

tk.Button(
    actions,
    text="NEXT STAGE →",
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    padx=15,
    pady=10,
    relief="flat",
    command=lambda: change_stage(1)
).pack(side="left", padx=5)

tk.Button(
    actions,
    text="DELETE ORDER",
    bg=RED,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    padx=15,
    pady=10,
    relief="flat",
    command=delete_order
).pack(side="right", padx=5)

# ---------------- SUMMARY ----------------

summary = tk.Label(
    root,
    text="",
    bg=DARK,
    fg=WHITE,
    font=("Arial", 11, "bold"),
    pady=13
)
summary.pack(fill="x", side="bottom")

# ---------------- START APPLICATION ----------------

refresh_orders()

root.mainloop()
