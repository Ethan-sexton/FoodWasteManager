import tkinter as tk
from PopupWindow import PopupWindow as pw, EditPopupWindow
class RightClickMenu(tk.Menu):
    def __init__(self, master, db, update, get_current_sort):
        super().__init__(master, tearoff=0)
        self.master = master
        self.update = update
        self.db = db
        self.get_current_sort = get_current_sort
        self.selected_row_index = None  # 0-based row index in grid
        self.add_command(label="Edit", command=self.edit_item)
        self.add_command(label="Delete", command=self.delete_item)

    def show_right_menu(self, event):
        # Determine which grid widget (label) is under the pointer and record its row
        widget = self.master.winfo_containing(event.x_root, event.y_root)
        try:
            grid_info = widget.grid_info()
            # Labels are placed starting at grid row 1, so convert to 0-based index
            self.selected_row_index = int(grid_info.get('row', 1)) - 1
        except Exception:
            self.selected_row_index = None
        tk.Menu.tk_popup(self, event.x_root, event.y_root)

    def edit_item(self):
        # Use the row index determined from the widget under the cursor
        row_to_edit = self.selected_row_index if self.selected_row_index is not None else 0
        current_sort = self.get_current_sort()
        EditPopupWindow(self.master, self.db, self.update, row_to_edit, current_sort)

    def delete_item(self):
        # Use the row index determined from the widget under the cursor
        row_to_delete = self.selected_row_index if self.selected_row_index is not None else 0
        current_sort = self.get_current_sort()
        self.db.deleteRow(row_to_delete, current_sort)
        self.update()