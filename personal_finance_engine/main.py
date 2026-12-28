#ID, Date, Description, Category, Amount, Type#

# Menu
print("Welcome to Expense Tracker!")
print("Menu:" \
"1. Add Expense\n" \
"2. View Expenses\n" \
"3. Edit a transaction\n" \
"4. Delete a transaction\n" \
"5. View monthly summaries\n" \
"6. Manage budgets\n" \
"7. Exit\n")
select = input("Enter your choice: ")
if select == "6":
    print("1. Add a budget\n" \
            "2. Edit a budget\n" \
            "3. View Monthly budgets\n" \
            "4. Check budget status\n" \
            )
    choice = input("Enter your choice: ")
    ...
elif select == "1":
    from storage import id_counter
    from finance import add_t
    new_id = id_counter()
    add_t(new_id)
elif select == "2":
    from finance import display_transactions
    display_transactions()

else:
    print("Invalid choice. Please select a valid option.")
