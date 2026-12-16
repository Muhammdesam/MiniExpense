from expense import add_expense, list_expenses, total_expenses, delete_expense, clear_expenses, count_expenses


def main():
    while True:
        print("\n===== MiniExpense =====")
        print("1. Add Expense")
        print("2. List Expenses")
        print("3. Total Expenses")
        print("4. Delete Expense")
        print("5. Clear All Expenses")
        print("6. Count Expenses")
        print("7. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                print(add_expense(amount))
            except ValueError:
                print("Invalid number")

        elif choice == "2":
            print("Expenses:", list_expenses())

        elif choice == "3":
            print("Total:", total_expenses())

        elif choice == "4":
            try:
                amount = float(input("Enter amount: "))
                print(delete_expense(amount))
            except ValueError:
                print("Invalid number")

        elif choice == "5":
            print(clear_expenses())

        elif choice == "6":
            print("Number of expenses:", count_expenses())

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()