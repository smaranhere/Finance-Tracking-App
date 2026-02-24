from expense import Expense
import calendar
import datetime

def main():
    print("💡 Expense tracker is now running!")
    expense_file_path="expenses.csv"
    budget=20000

    #Get user input for expense
    expense=get_user_expenses()

    #Write their expense to a file
    write_to_file(expense, expense_file_path)


    #Read file and summarize expenses
    summarize_expenses(expense_file_path, budget)

def get_user_expenses():
    print("💡 Getting User Experience")
    expense_name=input("Enter expense name: ")
    expense_amount=float(input("Enter expense amount: "))
    print(f"You have entered {expense_name},{expense_amount}")

    expense_categories=[
        "🌭 Food",
        "🏚️ Home(Mortgage/Rent)",
        "💼 Work",
        "🌟 Misc",
        "🤼 Recreation"
    ]

    while True:
        print("Select the category you want: ")
        for i,category_name in enumerate(expense_categories):
            print(f"{i+1}) {category_name}")
        
        value_range=f"[1-{len(expense_categories)}]"
        selected_option = int(input(f"Enter a category number: {value_range} "))-1
        
        if i in range(len(expense_categories)):
            selected_category= expense_categories[selected_option]
            new_balance=Expense(
                name=expense_name,category=selected_category,amount=expense_amount
                )
            return new_balance
        else:
            print("You have entered an invalid option. Please try again")

    
def write_to_file(expense: Expense, expense_file_path): #Here we are using type hinting to specify that the expense parameter should be of type Expense and the expense_file_path should be a string.
    print(f"💡 Saving User Expense : {expense} to {expense_file_path}")
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")

def summarize_expenses(expense_file_path, budget):
    print("💡 Summarizing User Expense :")
    expenses: list[Expense]=[]
    with open(expense_file_path,"r") as f:
        lines=f.readlines()
        for line in lines:
            expense_name,expense_category,expense_amount=line.strip().split(",") #Unpacking and storing in respective variables.
            line_expense= Expense(
                name=expense_name, category=expense_category, amount= float(expense_amount)
            )
            expenses.append(line_expense)
    
    amount_by_category={}
    for expense in expenses:
        key=expense.category
        if key in amount_by_category:
            amount_by_category[key]+= expense.amount
        else:
            amount_by_category[key]=expense.amount
    print("Total grouped expenses: ")
    for key, amount in amount_by_category.items():
        print(f"  {key} : ${amount} ")
    
    total_spent= sum([ex.amount for ex in expenses])
    print(f"💳You have spent a total of ${total_spent} this month!")

    remaining_budget= budget - total_spent
    print(f"✅You have a remaining budget of ${remaining_budget} this month!")

    now=datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    daily_budget= remaining_budget/remaining_days
    print(f"🎯To stay on track you can spend ${daily_budget} per day.")



if __name__ == "__main__":
    main()