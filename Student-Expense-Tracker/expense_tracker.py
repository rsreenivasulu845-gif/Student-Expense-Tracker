import datetime

FILE_NAME = "expenses.txt"

def add_expense():
    try:
        amount = float(input("Enter expense amount: "))
        category = input("Enter category (Food/Travel/Books/etc): ")
        date = datetime.date.today()

        with open(FILE_NAME, "a") as file:
            file.write(f"{date},{category},{amount}\n")

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount. Please enter numbers only.")

def view_expenses():
    total = 0
    print("\nDate\t\tCategory\tAmount")
    print("---------------------------------------")

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                date, category, amount = line.strip().split(",")
                print(f"{date}\t{category}\t{amount}")
                total += float(amount)

        print("---------------------------------------")
        print(f"Total Expense: ₹{total}")

    except FileNotFoundError:
        print("No expenses recorded yet.")
def show_pie_chart():
    import matplotlib.pyplot as plt

    expenses = {}

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                date, category, amount = line.strip().split(",")
                amount = float(amount)
                expenses[category] = expenses.get(category, 0) + amount

        if not expenses:
            print("No data available for chart.")
            return

        categories = list(expenses.keys())
        amounts = list(expenses.values())

        plt.figure()
        plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=140)
        plt.title("Student Expense Distribution")
        plt.show()

    except FileNotFoundError:
        print("No expenses recorded yet.")


def main():
    while True:
        print("\n====== Student Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Expense Pie Chart")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_pie_chart()
        elif choice == "4":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
