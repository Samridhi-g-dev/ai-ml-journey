from storage import read_transactions, save_transaction, read_budgets

# main will import id_counter to generate id to call add_t

def add_t(new_id):
    date = input("Enter the date (DD-MM-YYYY): ")
    description = input("Enter the description: ")
    category = input("Enter the category: ")
    try:
        amount = float(input("Enter the amount (in digits): "))
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return
    type = input("Enter the transaction type (income/expense): ")
    new_trans = {
        "id": new_id,
        "date": date,
        "description": description,
        "category": category,
        "amount": amount,
        "transaction_type": type
    }
    save_transaction(new_trans)

def display_transactions():
    transactions = read_transactions()
    if not transactions:
        print("No transactions found.")
        return
    print("Transaction Display Options:" \
               "1. Display all transactions\n" \
               "2. Filter by date range\n" \
               "3. Filter by category\n" \
               "4. Filter by transactiontype\n")
    filter = input("Enter your choice: ")
    if filter == "1":
        pass
    elif filter == "2":
        # !!! FIX !!!: The date filtering thing needs to be fixed as csv currently reads and compares them as strings only.
        start_date = input("Enter the start date (DD-MM-YYYY): ")
        end_date = input("Enter the end date (DD-MM-YYYY): ")
        transactions = [t for t in transactions if start_date <= t['date'] <= end_date]
    elif filter == "3":
        category = input("Enter the category: ")
        transactions = [t for t in transactions if t['category'].lower() == category.lower()]
    elif filter == "4":
        type = input("Enter the type (income/expense): ")
        transactions = [t for t in transactions if t["transaction_type"] .lower() == type.lower()]
    else:
        print("Invalid choice. Displaying all transactions.")

    print(f"{'ID':<10}{'Date':<15}{'Description':<30}{'Category':<20}{'Amount':<15}{'Transaction Type':<10}")
    print("_" * 100)
    for t in transactions:
        print(f"{t['id']:<10}{t['date']:<15}{t['description']:<30}{t['category']:<20}{t['amount']:<15}{t['transaction_type']:<10}")
    print("_" * 100)

# Budget Handling functions
# 2. Edit a budget
def edit_b(category, month):
    budgets = read_budgets()
    for b in budgets:
        if b['category'].lower() == category.lower() and b['month'].lower == month.lower():
            print(f"Current budget for {category} in {month} is {b['limit']}.")
            new_limit = input("Enter the new budget limit: ")
            b['limit'] = new_limit
            return b 
            # But as we see, this only changes the budget in memory, not in the CSV file. We need to save the updated budgets back to the CSV file.
            #for that, we can use the save_budget function to save the updated budgets back to the CSV file.
            # but save_budget function currently only appends a new budget to the CSV file, we need to modify it to overwrite the existing budgets in the CSV file.