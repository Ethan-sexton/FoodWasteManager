import sqlite3

class FoodDatabase:
    con = ''
    cur = ''

    def __init__(self):
        self.con = sqlite3.connect("food-waste-management.db")
        self.cur = self.con.cursor()
        createQuery = '''
            CREATE TABLE IF NOT EXISTS StoredFood (
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(50) NOT NULL,
            quantity INTEGER NOT NULL,
            obtained DATE NOT NULL,
            frozen DATE,
            bestBy DATE NOT NULL
            );'''
        
        self.cur.execute(createQuery)
        
        result = self.cur.execute("PRAGMA table_info(StoredFood)")
        if str(result) is not None:
            print("StoredFood table created")
            self.con.commit()
            
    def __del__(self):
        self.cur.close()
        self.con.close()

    def addItem(self, item, quantity, obtained, frozen, bestBy):
        addQuery = """
            INSERT INTO StoredFood (name, quantity, obtained, frozen, bestBy)
            VALUES (?, ?, ?, ?, ?);
        """
        params = (item, quantity, obtained, frozen, bestBy)
        self.cur.execute(addQuery, params)
        self.con.commit()

    def selectItem(self, item, quantity, obtained, frozen, bestBy):
        selectQuery = """
            SELECT *
            FROM StoredFood
            WHERE name = ?
            AND quantity = ?
            AND obtained = ?
            AND frozen = ?
            AND bestBy = ?;
            """
        params = (item, quantity, obtained, frozen, bestBy,)
        res = self.cur.execute(selectQuery, params)

        results = []
        
        return results

    def selectId(self, wantedID):
        query = "SELECT * FROM StoredFood WHERE id = ?;"
        params = (wantedID,)
        res = self.cur.execute(query, params)
        rows = res.fetchall()
        return rows if rows else -1
    
    def deleteTable(self, confirmed='n'):
        confirm = ''
        if confirmed=='n': confirm = input("Are you sure you want to delete the StoredFood table? (no to cancel)\n")
        if confirm.lower() == "no":
            print("Deletion cancelled")
            return
        query = "DROP TABLE IF EXISTS StoredFood;"
        self.cur.execute(query)
        self.con.commit()
        print("Table 'StoredFood' deleted")

    def deleteRow(self, row_to_delete, sort_column=None):
        # Select the exact displayed row using ORDER BY and OFFSET
        # row_to_delete is 0-based index relative to the displayed list
        if sort_column:
            query = f"SELECT id FROM StoredFood ORDER BY {sort_column} COLLATE NOCASE LIMIT 1 OFFSET ?;"
        else:
            query = "SELECT id FROM StoredFood ORDER BY id ASC LIMIT 1 OFFSET ?;"
        res = self.cur.execute(query, (row_to_delete,))
        row = res.fetchone()
        if not row:
            return
        id_to_delete = row[0]
        query = "DELETE FROM StoredFood WHERE id = ?;"
        self.cur.execute(query, (id_to_delete,))
        self.con.commit()

    def deleteItem(self, name):
        query = "DELETE FROM Storedfood WHERE name = ?;"
        self.cur.execute(query, (name,))
        self.con.commit()


    def getRowData(self, row_index, sort_column=None):
        # Return the exact displayed row using ORDER BY and OFFSET
        if sort_column:
            query = f"SELECT name, quantity, obtained, frozen, bestBy FROM StoredFood ORDER BY {sort_column} COLLATE NOCASE LIMIT 1 OFFSET ?;"
        else:
            query = "SELECT name, quantity, obtained, frozen, bestBy FROM StoredFood ORDER BY id ASC LIMIT 1 OFFSET ?;"
        res = self.cur.execute(query, (row_index,))
        row = res.fetchone()
        return list(row) if row else None

    def getRowId(self, row_index, sort_column=None):
        # Return the id of the exact displayed row using ORDER BY and OFFSET
        if sort_column:
            query = f"SELECT id FROM StoredFood ORDER BY {sort_column} COLLATE NOCASE LIMIT 1 OFFSET ?;"
        else:
            query = "SELECT id FROM StoredFood ORDER BY id ASC LIMIT 1 OFFSET ?;"
        res = self.cur.execute(query, (row_index,))
        row = res.fetchone()
        return row[0] if row else None

    def updateItem(self, item_id, name, quantity, obtained, frozen, bestBy):
        query = """
            UPDATE StoredFood
            SET name = ?, quantity = ?, obtained = ?, frozen = ?, bestBy = ?
            WHERE id = ?;
        """
        params = (name, quantity, obtained, frozen, bestBy, item_id)
        self.cur.execute(query, params)
        self.con.commit()

    def resetDatabase(self):
        confirm = input("Are you sure you want to reset the database? (no to cancel)\n")
        if confirm.lower() == "no":
            print("Reset cancelled")
            return
        self.deleteTable('y')
        print("New database created")
        return FoodDatabase()

    def parseResults(self, result):
        # Remove the id column (index 0) from each row for display purposes
        # Provide res.fetchall(), return a nested list of [(table)[(row)]]
        parsedResult = [list(row)[1:] for row in result]
        return parsedResult

    def getAll(self):
        query = "SELECT * FROM StoredFood;"
        res = self.cur.execute(query)
        return self.parseResults(res)

    def printAll(self):
        query = "SELECT * FROM StoredFood;"
        res = self.cur.execute(query)
        for row in res.fetchall():
            print(row)

    def rowCount(self):
        query = "SELECT COUNT (*) FROM StoredFood;"
        res = self.cur.execute(query)
        return int(res.fetchone()[0])

    def totalItems(self):
        query = "SELECT SUM(quantity) FROM StoredFood;"
        res = self.cur.execute(query)
        return int(res.fetchone()[0])

    def sortItems(self, toSort):
        validColumns = ['name', 'quantity', 'obtained', 'frozen', 'bestBy']
        if toSort not in validColumns:
            raise Exception("Sort column not found")
        # Use string formatting for column name (safe since we validate against whitelist)
        # COLLATE NOCASE makes sorting case-insensitive
        query = f"SELECT * FROM StoredFood ORDER BY {toSort} COLLATE NOCASE;"
        res = self.cur.execute(query)
        return self.parseResults(res)
