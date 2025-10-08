# -------------------------------
# Smart Expense Tracker
# Made by: Saqib Umar
# (Python Beginner Project)
# -------------------------------

# ye class ek single expense ka data rakhti hai
class Expense:
    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category


# ye class budget aur sare expenses handle karti hai
class ExpenseTracker:
    def __init__(self, budget):
        self.budget = budget
        self.expenses = []

    def add_expense(self, name, amount, category):
        new_expense = Expense(name, amount, category)
        self.expenses.append(new_expense)
        print("Expense add ho gaya!\n")

    def total_spent(self):
        total = 0
        for e in self.expenses:
            total = total + e.amount
        return total

    def remaining_budget(self):
        return self.budget - self.total_spent()

    def show_summary(self):
        print("\n----- Expense Summary -----")
        cat_total = {}
        for e in self.expenses:
            if e.category in cat_total:
                cat_total[e.category] += e.amount
            else:
                cat_total[e.category] = e.amount

        for c, a in cat_total.items():
            print(c, ":", "Rs.", a)

        print("----------------------------")
        print("Total Spent:", self.total_spent())
        print("Remaining Budget:", self.remaining_budget())
        print("----------------------------")

    def highest_spent_category(self):
        if len(self.expenses) == 0:
            print("Abhi tak koi expense add nahi hua.\n")
            return

        cat_total = {}
        for e in self.expenses:
            if e.category in cat_total:
                cat_total[e.category] += e.amount
            else:
                cat_total[e.category] = e.amount

        highest_cat = max(cat_total, key=cat_total.get)
        print("Sabse zyada kharch hua:", highest_cat, "Rs.", cat_total[highest_cat])
        print()


# ===============================
# Main Program Starts Here
# ===============================
print("===================================")
print("     Welcome to Expense Tracker")
print("===================================")

budget = float(input("Enter your monthly budget (Rs.): "))
tracker = ExpenseTracker(budget)

while True:
    print("\n1. Add Expense")
    print("2. View Summary")
    print("3. Highest Spending Category")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        tracker.add_expense(name, amount, category)

    elif choice == "2":
        tracker.show_summary()

    elif choice == "3":
        tracker.highest_spent_category()

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Try again.")
