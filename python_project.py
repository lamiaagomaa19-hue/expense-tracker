#  اطلع علي الكودين 



# import tkinter as tk
# from tkinter import ttk
# from datetime import datetime


# window = tk.Tk()
# window.geometry("800x600")
# window.title("Expense Tracker")
# window.config(bg="#44484B")
# #هعمل frame جوه ال window انظم فيه كل عناصر الادخال 

# frame_input = tk.Frame(window, bg="#384B52")
# frame_input.pack(pady=20 ,padx=10 )
# frame_input.columnconfigure(0, minsize=300)  
# frame_input.columnconfigure(1, minsize=400) 


# label_amount = ttk.Label(frame_input, text="Amount:")
# label_amount.grid(row=0, column=0, padx=5, pady=5, sticky="w")
# entry_amount = ttk.Entry(frame_input, width=10)
# entry_amount.grid(row=0, column=1, padx=5, pady=5)

# label_currency = ttk.Label(frame_input, text="Currency:")
# label_currency.grid(row=1, column=0, padx=5, pady=5, sticky="w")
# currency_cb = ttk.Combobox(frame_input, values=["USD", "EUR", "EGP", "GBP"], width=8)
# currency_cb.current(0)
# currency_cb.grid(row=1, column=1, padx=5, pady=5)


# ttk.Label(frame_input, text="Category:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
# categories = ["Life Expenses", "Electricity", "Gas", "Rental", "Grocery", "Savings", "Education", "Charity"]
# combo_category = ttk.Combobox(frame_input, values=categories)
# combo_category.current(0)
# combo_category.grid(row=2, column=1, padx=5, pady=5)


# ttk.Label(frame_input, text="Payment Method:").grid(row=4, column=0, padx=5, pady=5, sticky="w")

# payment_methods = ["Cash", "Credit Card", "Paypal"]
# combo_payment = ttk.Combobox(frame_input, values=payment_methods)
# combo_payment.current(0)
# combo_payment.grid(row=4, column=1, padx=5, pady=5)



# ttk.Label(frame_input, text="Date:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
# entry_date = ttk.Entry(frame_input, width=15)
# entry_date.grid(row=3, column=1, padx=5, pady=5)
# entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))




# def update_total():
#     total_usd = 0
#     for item in tree.get_children(): 
#         values = tree.item(item)["values"]  
#         if values[1] == "USD": 
#             try:
#                 total_usd += float(values[0])  
#             except ValueError:
#                 pass 

#     if tree.get_children():
#         last_item = tree.get_children()[-1]
#         if tree.item(last_item)["values"][0] == "Total":
#             tree.delete(last_item)


#     tree.insert("", "end", values=("Total", "USD", "", "", f"{total_usd:.2f}"))


# def add_expense():
#     amount = entry_amount.get()
#     currency = currency_cb.get()
#     category = combo_category.get()
#     payment = combo_payment.get()
#     date = entry_date.get()

#     if amount.strip() == "":
#         return

#     tree.insert("", "end", values=(amount, currency, category, payment, date))
#     entry_amount.delete(0, tk.END)
#     entry_amount.focus()

#     update_total()

# btn_add = ttk.Button(window, text=" Add Expense", command=add_expense)
# btn_add.pack(pady=10)
    
# columns = ("Amount", "Currency", "Category", "Payment Method", "Date")
# tree = ttk.Treeview(window, columns=columns, show="headings", height=10)

# for col in columns:
#     tree.heading(col, text=col)
#     tree.column(col, width=150, anchor="center")

# tree.pack(padx=20, pady=10, fill="both", expand=True)

# window.mainloop()





#هنا لو عايز اشتغل اونلايتن و استخدم requests

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import requests

window = tk.Tk()
window.geometry("900x600")
window.title("Expense Tracker")
window.config(bg="#44484B")

frame_input = tk.Frame(window, bg="#384B52")
frame_input.pack(pady=20, padx=10, fill="x")
frame_input.columnconfigure(0, minsize=200)
frame_input.columnconfigure(1, minsize=300)

ttk.Label(frame_input, text="Amount:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_amount = ttk.Entry(frame_input, width=15)
entry_amount.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame_input, text="Currency:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
currency_cb = ttk.Combobox(frame_input, values=["USD", "EUR", "EGP", "GBP"], width=12)
currency_cb.current(0)
currency_cb.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(frame_input, text="Category:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
categories = ["Life Expenses", "Electricity", "Gas", "Rental", "Grocery", "Savings", "Education", "Charity"]
combo_category = ttk.Combobox(frame_input, values=categories, width=18)
combo_category.current(0)
combo_category.grid(row=2, column=1, padx=5, pady=5)

ttk.Label(frame_input, text="Payment Method:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
payment_methods = ["Cash", "Credit Card", "Paypal"]
combo_payment = ttk.Combobox(frame_input, values=payment_methods, width=18)
combo_payment.current(0)
combo_payment.grid(row=3, column=1, padx=5, pady=5)

ttk.Label(frame_input, text="Date:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
entry_date = ttk.Entry(frame_input, width=20)
entry_date.grid(row=4, column=1, padx=5, pady=5)
entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))


def add_expense():
    amount = entry_amount.get()
    currency = currency_cb.get()
    category = combo_category.get()
    payment = combo_payment.get()
    date = entry_date.get()
    if amount.strip() == "":
        messagebox.showwarning("Input Error", "Please enter an amount!")
        return
    try:
        float(amount)
    except ValueError:
        messagebox.showwarning("Input Error", "Amount must be a number!")
        return
    tree.insert("", "end", values=(amount, currency, category, payment, date))
    entry_amount.delete(0, tk.END)
    entry_amount.focus()
    update_total()

btn_add = ttk.Button(window, text="➕ Add Expense", command=add_expense)
btn_add.pack(pady=10)

columns = ("Amount", "Currency", "Category", "Payment Method", "Date")
tree = ttk.Treeview(window, columns=columns, show="headings", height=12)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")
tree.pack(padx=20, pady=10, fill="both", expand=True)

def convert_to_usd(amount, currency):
    if currency == "USD":
        return float(amount)
    try:
        response = requests.get("https://api.exchangerate.host/latest?base=USD")
        data = response.json()
        rates = data["rates"]
        rate = rates.get(currency, None)
        if rate is None:
            return float(amount)
        return float(amount) / rate
    except:
        return float(amount)

def update_total():
    total_usd = 0
    for item in tree.get_children():
        values = tree.item(item)["values"]
        if values[0] == "Total":
            continue
        total_usd += convert_to_usd(values[0], values[1])
    children = tree.get_children()
    if children:
        last_item = children[-1]
        if tree.item(last_item)["values"][0] == "Total":
            tree.delete(last_item)
    tree.insert("", "end", values=("Total", "USD", "", "", f"{total_usd:.2f}"))


window.mainloop()