import tkinter as tk
from FoodDatabase import FoodDatabase
from PopupWindow import PopupWindow
from RightClickMenu import RightClickMenu

from datetime import *

#Global Variables
DATE_FORMAT = "%m-%d-%y"
CURRENT_DATE = datetime.strptime(date.today().strftime("%m-%d-%y"), DATE_FORMAT)
WARNING_TIME = timedelta(days=4)
EXPIRED_TIME = timedelta(days=1)


root = tk.Tk()
root.title("Food Manager")
root.state('zoomed')
labels = []
db = FoodDatabase()
current_sort = None  # Track current sort column

def get_color(text, row, col):
    color = 'ghost white'
    # Alternate row colors for better readability
    if int(row) % 2 == 1:
        color = 'gray64'
    # Column 4 is the expiration date - color code based on days remaining
    if int(col) == 4:
        expires = datetime.strptime(text, DATE_FORMAT)
        days_until = expires - CURRENT_DATE
        if days_until <= EXPIRED_TIME:
            color = 'firebrick1'
        elif days_until <= WARNING_TIME:
            color = 'dark orange'
    return color

def create_header_button(button_text, button_column, button_span, sort_column=None):
    command = lambda: sort_by_column(sort_column) if sort_column else None
    tk.Button(root, text=button_text, font=('Lexend', 15), height=3, command=command).grid(
    row=0,
    column=button_column,
    columnspan=button_span,
    sticky="ew",)

def sort_by_column(column):
    global current_sort
    current_sort = column
    create_food_grid()

def create_food_grid():

    for label in labels:
        label.destroy()

    # Use sorted data if a sort column is selected, otherwise get all
    if current_sort:
        text_items = db.sortItems(current_sort)
    else:
        text_items = db.getAll()
    database_length = len(text_items)
    for grid_row in range(1,database_length+1):
        for grid_col in range(5):
            label_text = text_items[grid_row-1][grid_col]
            label_color = get_color(label_text, grid_row - 1, grid_col)
            label = tk.Label(
                root,
                bg = label_color,
                text = label_text,
                width=20)
            label.grid(
                row = grid_row,
                column = grid_col,)
            labels.append(label)

def create_headers():
    headers = [("Food", "name"), ("Quantity", "quantity"), ("Date Purchased", "obtained"), 
               ("Date Frozen", "frozen"), ("Expiration Date", "bestBy")]
    for col_num, (header_text, sort_col) in enumerate(headers):
        create_header_button(header_text, col_num, 1, sort_col)

def home_page():
    create_headers()
    create_food_grid()

UPDATE_INFO = lambda: create_food_grid()

def get_current_sort():
    return current_sort

def display_right_menu():
    menu = RightClickMenu(root, db, UPDATE_INFO, get_current_sort)
    root.bind("<Button-3>", menu.show_right_menu)

def open_popup():
    PopupWindow(root, db, UPDATE_INFO)

def main():
    home_page()
    display_right_menu()

    button1 = tk.Button(root, text="+", command=open_popup)
    button1.grid(row= 0 , column=6, pady=20)

    root.mainloop()

main()