import mysql.connector
from datetime import datetime

class ExpenseTracker:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",             # update with your MySQL username
            password="yourpassword"  # update with your MySQL password
        )
        self.cursor = self.conn.cursor()
        self.setup_database()

    def setup_database(self):
        self.cursor.execute('CREATE DATABASE IF NOT EXISTS ExpenseDB')
        self.cursor.execute("USE ExpenseDB")
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INT AUTO_INCREMENT PRIMARY KEY,
                date DATE,
                category VARCHAR(50),
                description VARCHAR(255),
                amount DECIMAL(10,2)
            )
        """)
        self.conn.commit()

    def add_expense(self):
        date = datetime.now().strftime("%Y-%m-%d")
        category = input("Enter category (Food/Travel/Shopping/etc.): ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))

        query = "INSERT INTO expenses (date, category, description, amount) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(query, (date, category, description, amount))
        self.conn.commit()
        print("Expense recorded successfully.")

    def view_expenses(self):
        self.cursor.execute("SELECT id, date, category, description, amount FROM expenses")
        rows = self.cursor.fetchall()
        print("\nAll Expenses:")
        for row in rows:
            print(f"[{row[0]}] {row[1]} | {row[2]} | {row[3]} | Rs.{row[4]}")

    def view_by_category(self):
        category = input("Enter category: ")
        query = "SELECT date, description, amount FROM expenses WHERE category = %s"
        self.cursor.execute(query, (category,))
        rows = self.cursor.fetchall()
        print(f"\nExpenses under {category}:")
        for row in rows:
            print(f"{row[0]} | {row[1]} | Rs.{row[2]}")

    def total_expenses(self):
        self.cursor.execute("SELECT SUM(amount) FROM expenses")
        total = self.cursor.fetchone()[0]
        print(f"\nTotal Spent: Rs.{total if total else 0}")

    def run(self):
        while True:
            print("\nPersonal Expense Tracker")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. View by Category")
            print("4. Total Expenses")
            print("5. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.view_by_category()
            elif choice == "4":
                self.total_expenses()
            elif choice == "5":
                print("Exiting")
                break
            else:
                print("Invalid option")

        self.cursor.close()
        self.conn.close()


if __name__ == "__main__":
    app = ExpenseTracker()
    app.run()
