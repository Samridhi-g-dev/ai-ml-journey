# AI/ML Journey

# 🤑 1\. Personal Finance Engine

First project in the series of AI/ML learning journey tasks. This project aims to build understanding of using Python and CSV file handling skills while building a stage 1 MVP of this project.

- Allows user to add/edit/delete a transaction (incoming and outgoing)  
- Stores records in a CSV file  
- Allows users to add, edit categorical budgets  
- Provides monthly reports of the transactions.

## Problem Statement:

This project aims to provide a means for students and working adults alike to manage finances. Most finance handling systems assume every person wanting to learn financial management has a source of their own regular income which may not be true for all students. So, this personalized finance engine takes that into account allowing the student to add a transaction of Money flowing “in” or “out” of the system regardless of whether its income, gift money, allowance, etc. And the csv storing system allows for them to visibly and easily monitor, store and edit transactions they make in ongoing life to learn to be more responsible with money on the way.

## Features:

- Allows user to add/edit/delete a transaction (incoming and outgoing)  
- Stores records in a CSV file  
- Allows users to add, edit categorical budgets  
- Provides monthly reports of the transactions.

## Tech Stack:

- Python  
- CSV (DictReader & DictWriter)  
- JSON

## Architecture:

*(ongoing in the process so not final yet)*  
***main.py***: Python file responsible for handling interactions with the user such as displaying menu and calling required functions from relevant files as per the choices made by the user to perform tasks.  
***finances.py***: Stores functions responsible for managing calculations & allocations related to transaction handling.  
***storage.py**:* Stores functions responsible for file handling in terms of storing and calling data from the csv files.  
***transactions.csv***: The csv file that stores the transaction data. Called in dictionary data structure format. Fieldnames are: \['id', 'date', 'description', 'category', 'amount', 'transaction\_type'\]  
***budgets.csv***: The csv file that stores the budgets per month and category as per set by the user. Fieldnames are: \['month', 'category', 'limit'\]  
***budgets.py***: Stores functions responsible for managing allocations and problem solving related to budget handling.

## What I’ve learnt:

(project ongoing)

## Future Improvements:

- Adding an option to manage overall budgets alongside categorical budgets as well.  
- Developing a better UI and visuals such as through implementation of matplotlib, etc.