from tkinter import *
from tkinter import messagebox
from main_calculator import calculatorOfCalories
import sqlite3

### Sqlite basics
con = sqlite3.connect("fit_dream.db") # connect
cur = con.cursor() # cursor

# Create table in DB
cur.execute("""
    CREATE TABLE IF NOT EXISTS user_data (
            name_of_product TEXT,
            calories_in_product REAL
    )            
"""
)
# Commit
con.commit()


### Tkinter functions

# Clear user entrys function
def clear_user_entry():
    user_entry_name.delete(0, END)
    user_entry_calories.delete(0, END)
    user_entry_grams.delete(0, END)

# Add to product to list function
def add_to_list():
    # Geting all data from user entry
    entered_text_name = user_entry_name.get()
    entered_text_calories = user_entry_calories.get()
    entered_text_grams = user_entry_grams.get()

    # Checking for a bugs
    if len(entered_text_name) > 30:
        messagebox.showerror("Error!", "Please, enter a name of product, which size less than 30 symbols.")
        clear_user_entry()
        return

    # Main code for add to list
    try:
        # Converting some data to float
        calories_of_product_per100g = float(entered_text_calories)
        gramsOfProduct = float(entered_text_grams)

        # Checking for a bugs
        if calories_of_product_per100g >= 2000 or calories_of_product_per100g <= 0:
            messagebox.showerror("Error!", "Please, enter calories per 100 grams correctly. (calories in product must be bigger than 0 and less than 2000)")
            clear_user_entry()
            return
        elif gramsOfProduct >= 2000 or gramsOfProduct <= 0:
            messagebox.showerror("Error", "Please, enter how many grams weighs product correctly. (grams must be bigger than 0 and less than 3000)")
            clear_user_entry()
            return

        # Calculation (How many calories in product)
        calories_in_product = calculatorOfCalories(calories_of_product_per100g, gramsOfProduct)

        # Saving all data in DB
        cur.execute("INSERT INTO user_data (name_of_product, calories_in_product) VALUES (?, ?)", (entered_text_name, round(calories_in_product, 2),))
        con.commit()

        # Display func
        display_text()

    except ValueError:
        messagebox.showerror("Error!", "Please, enter data correctly.")

    # Clear func call
    clear_user_entry()

# Funcion clear list
def clear_list():
    # Clear listbox
    listbox.delete(0, END)

    # DB clear
    cur.execute("DELETE FROM user_data")
    con.commit()

    # Display func call
    display_text()

# Display Function
def display_text():
    # So that data is not duplicated we are clear all listbox
    listbox.delete(0, END)

    # DB select data
    cur.execute("SELECT name_of_product, calories_in_product FROM user_data")
    all_info_of_product = cur.fetchall()

    # Loop for print data from DB to display
    for row in all_info_of_product:
        name = row[0]
        calories = row[1]
        listbox.insert(END, f"Product: {name} | Calories in this product: {calories}")

    # Selecting from DB sum of all elements called 'calories_in_product' for future displaying total calories
    cur.execute("SELECT SUM(calories_in_product) FROM user_data")
    total_row = cur.fetchone()

    # Checking for bugs and errors
    total_calories = total_row[0] if total_row[0] is not None else 0
    # And finalyyy - displaying total calories on screennnnnn
    display_calories_text.set(f"Total calories: {round(total_calories, 2)}")

### Tkinter basics
root = Tk()
root.title("Fit Dreams")
root.geometry('1000x800')
root.resizable(False, False)

# Display total calories
display_calories_text = StringVar()

# Label 1
label = Label(root, textvariable=display_calories_text) 
label.pack()


# Label 1
name_of_product_label = Label(root, text="Enter name of product: ") 
name_of_product_label.pack()

# User input
user_entry_name = Entry(root, width=50)
user_entry_name.pack(pady=10)


# Label 2
calories_of_product_per100g_label = Label(root, text="Enter calories per 100 grams of product: ") 
calories_of_product_per100g_label.pack()

# User input
user_entry_calories = Entry(root, width=50)
user_entry_calories.pack(pady=10)


# Label 3
gramsOfProduct_label = Label(root, text="Enter how many grams of product: ") 
gramsOfProduct_label.pack()

# User input
user_entry_grams = Entry(root, width=50)
user_entry_grams.pack(pady=10)


# Add to list button
add_btn = Button(root, text="Add product to list", command=add_to_list)
add_btn.pack()


# Clear list button
clear_btn = Button(root, text="Clear list", command=clear_list)
clear_btn.pack(pady=5)


# Empty label
listbox = Listbox(root, height=53, width=100)
listbox.pack(pady=10)


# All basics functions
display_text()

root.mainloop()

con.close()