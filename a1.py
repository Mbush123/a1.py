#Makayla Bush
#1374447

def calculate_expenses(expenses):
    return sum(expenses.values())

def get_warning(monthly_cashflow):
    if monthly_cashflow > 0:
        return""
    elif monthly_cashflow == 0:
        return"Warning: I have to be very careful with my spendings!"
    else:
        return "Danger: Debt! Reduce spendings or increase income!"



def main():

    my_expenses = {}

    while True:
        expense_name = input("Please enter your expense name: ")
        expense_value = float(input("Please enter your expense value: $"))
        my_expenses[expense_name] = expense_value

        cont = input("Add another expense? (y/n) ")
        if cont.lower() =='n':
            break

    total_expenses = calculate_expenses(my_expenses)
    print(f"My total monthly expenses are: ${total_expenses:.2f}")
    print()


    while True:
        regular_income = float(input("Please enter your regular monthly income: $"))
        gig_income = float(input("Please enter your monthly gig income: $"))

        if regular_income >= 0 and gig_income >= 0:
            break

    total_income = regular_income + gig_income
    print(f"My total monthly income is: ${total_income:.2f}")
    print()

    monthly_cashflow = total_income - total_expenses
    print(f"My total monthly cashflow is: ${monthly_cashflow:.2f}")
    print(get_warning(monthly_cashflow))

if __name__ == "__main__":
    main()
