import tkinter as tk
from datetime import date, datetime

class PopupWindow(tk.Toplevel):
    def __init__(self, master, db, update):
        self.db = db
        self.update = update
        self.top = tk.Toplevel(master)
        self.top.title('Food Entry')
        self.top.geometry('300x175')

        fields = ["Item Name: ", "Item Quantity: ", "Date Obtained: ", "Date Frozen: ", "Expiration: "]
        self.entries = []
        
        for i, field in enumerate(fields):
            tk.Label(self.top, text=field).grid(row=i, column=0)
            entry = tk.Entry(self.top)
            entry.grid(row=i, column=1)
            self.entries.append(entry)
            # Add "Today" button next to Date Obtained field
            if i == 2:
                tk.Button(self.top, text="Today", command=lambda e=entry: self.fill_today(e), width=5).grid(row=i, column=2)
        
        self.e1, self.e2, self.e3, self.e4, self.e5 = self.entries

        tk.Button(self.top, text="Add Item", command=self.submit_form).grid(row=5, column=1)

    def fill_today(self, entry):
        entry.delete(0, tk.END)
        entry.insert(0, date.today().strftime("%m-%d-%y"))

    def validate_date(self, date_string):
        if not date_string:  # Allow empty dates for optional fields like Date Frozen
            return True
        try:
            datetime.strptime(date_string, "%m-%d-%y")
            return True
        except ValueError:
            return False

    def submit_form(self):
        # Validate date fields (Date Obtained, Date Frozen, Expiration)
        date_obtained = self.e3.get()
        date_frozen = self.e4.get()
        expiration = self.e5.get()
        
        if not self.validate_date(date_obtained):
            self.show_error("Date Obtained must be in MM-DD-YY format")
            return
        if not self.validate_date(date_frozen):
            self.show_error("Date Frozen must be in MM-DD-YY format (or leave empty)")
            return
        if not self.validate_date(expiration):
            self.show_error("Expiration must be in MM-DD-YY format")
            return
        
        self.db.addItem(self.e1.get(), self.e2.get(), self.e3.get(), self.e4.get(), self.e5.get())
        self.update()
        self.e1.delete(0, tk.END)
        self.e2.delete(0, tk.END)
        self.e3.delete(0, tk.END)
        self.e4.delete(0, tk.END)
        self.e5.delete(0, tk.END)
        self.notify()

    def show_error(self, message):
        label = tk.Label(self.top, text=message, fg="red")
        label.grid(row=6, column=0, columnspan=2)
        # Auto-remove error after 3 seconds
        self.top.after(3000, label.destroy)

    def notify(self):
        label = tk.Label(self.top, text='Added!', fg="green")
        label.grid(row=6, column=1)


class EditPopupWindow(tk.Toplevel):
    def __init__(self, master, db, update, row_index, sort_column=None):
        self.db = db
        self.update = update
        self.row_index = row_index
        self.sort_column = sort_column
        self.item_id = db.getRowId(row_index, sort_column)
        self.top = tk.Toplevel(master)
        self.top.title('Edit Food Item')
        self.top.geometry('300x175')

        fields = ["Item Name: ", "Item Quantity: ", "Date Obtained: ", "Date Frozen: ", "Expiration: "]
        self.entries = []
        
        # Get existing data
        existing_data = db.getRowData(row_index, sort_column)
        
        for i, field in enumerate(fields):
            tk.Label(self.top, text=field).grid(row=i, column=0)
            entry = tk.Entry(self.top)
            entry.grid(row=i, column=1)
            if existing_data:
                entry.insert(0, existing_data[i])
            self.entries.append(entry)
            print(entry.get())
            # Add "Today" button next to Date Obtained field
            if i == 2:
                tk.Button(self.top, text="Today", command=lambda e=entry: self.fill_today(e), width=5).grid(row=i, column=2, columnspan=2)
            if i == 1:
                tk.Button(self.top, text="-", command=lambda e=entry: self.modify_value(e, -1), width=1,).grid(row=i, column=2, sticky="ew")
                tk.Button(self.top, text="+", command=lambda e=entry: self.modify_value(e, 1), width=1).grid(row=i, column=3, sticky="ew")
        

        self.e1, self.e2, self.e3, self.e4, self.e5 = self.entries

        tk.Button(self.top, text="Save Changes", command=self.submit_form).grid(row=5, column=1)

    def fill_today(self, entry):
        entry.delete(0, tk.END)
        entry.insert(0, date.today().strftime("%m-%d-%y"))

    def modify_value(self, entry, constant):
        val = int(entry.get()) + constant
        entry.delete(0, tk.END)
        entry.insert(0, val)


    def validate_date(self, date_string):
        """Validate date is in MM-DD-YY format"""
        if not date_string:  # Allow empty dates for optional fields like Date Frozen
            return True
        try:
            datetime.strptime(date_string, "%m-%d-%y")
            return True
        except ValueError:
            return False

    def submit_form(self):
        # Validate date fields (Date Obtained, Date Frozen, Expiration)
        name = self.e1.get()
        quantity = self.e2.get()
        date_obtained = self.e3.get()
        date_frozen = self.e4.get()
        expiration = self.e5.get()

        if int(quantity) <= 0:
            self.db.deleteItem(name)
        
        if not self.validate_date(date_obtained):
            self.show_error("Date Obtained must be in MM-DD-YY format")
            return
        if not self.validate_date(date_frozen):
            self.show_error("Date Frozen must be in MM-DD-YY format (or leave empty)")
            return
        if not self.validate_date(expiration):
            self.show_error("Expiration must be in MM-DD-YY format")
            return
        
        self.db.updateItem(self.item_id, self.e1.get(), self.e2.get(), self.e3.get(), self.e4.get(), self.e5.get())
        self.update()
        self.notify()

    def show_error(self, message):
        label = tk.Label(self.top, text=message, fg="red")
        label.grid(row=6, column=0, columnspan=2)
        # Auto-remove error after 3 seconds
        self.top.after(3000, label.destroy)

    def notify(self):
        label = tk.Label(self.top, text='Updated!', fg="green")
        label.grid(row=6, column=1)