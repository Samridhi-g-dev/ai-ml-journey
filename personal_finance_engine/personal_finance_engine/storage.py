import csv
import os

t_fieldnames = ['id', 'date', 'description', 'category', 'amount', 'transaction_type']
b_fieldnames = ['month', 'category', 'limit']

def transactions_csv_file():
    if not os.path.exists('transactions.csv'):
            with open('transactions.csv', mode='w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=t_fieldnames)
                writer.writeheader()
            return 0
    return 1
def budgets_csv_file():
    if not os.path.exists('budgets.csv'):
            with open('budgets.csv', mode='w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=b_fieldnames)
                writer.writeheader()
            return 0
    return 1
            

def id_counter():
    if transactions_csv_file() == 0:
        return "000001"
    with open('transactions.csv', mode='r', newline='') as file:
        reader = csv.DictReader(file)
        # finding highest id in the file
        last_id = 0
        for row in reader:
            if row is not None and 'id' in row and row['id'].isdigit():
                if int(row['id']) > last_id:
                    last_id = int(row['id'])
        next_id = last_id + 1
        next_id_str = f"{next_id:06d}"
    return next_id_str

def save_transaction(transaction):
    check = transactions_csv_file()
    with open("transactions.csv", mode="a", newline='') as file:
        new_trans = transaction
        if new_trans is None:
            return
        else:
            writer = csv.DictWriter(file, fieldnames=t_fieldnames)
            writer.writerow(new_trans)
            print("Transaction saved successfully!")

def read_transactions():
    check = transactions_csv_file()
    with open("transactions.csv", mode="r", newline='') as file:
        reader = csv.DictReader(file)
        transactions = list(reader)
        return transactions



def read_budgets():
    # finding a budget for a specific month and category
    check = budgets_csv_file()
    with open('budgets.csv', mode='r', newline='') as file:
        reader = csv.DictReader(file)
        budgets = list(reader)
        return budgets

def save_budget(budget):
    check = budgets_csv_file()
    with open('budgets.csv', mode='a', newline='') as file:
        new_budget = budget
        if new_budget is None:
            return
        else:
            writer = csv.DictWriter(file, fieldnames=b_fieldnames)
            writer.writerow(new_budget)
            for b in new_budget:
                print(f"Budget for {b['category']} in {b['month']} saved successfully!")
        # now we need to check if the budget already exists for the given month and category, if it does, we need to update it instead of adding a new one.
        # to save the updated budget, we
