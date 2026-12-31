# Personal Expense Tracker – Python CLI Application

## 1. Project Description

The Personal Expense Tracker is a beginner-friendly Python command-line application that reads expense records from a CSV file and displays useful spending information in the terminal.

This project demonstrates essential Python programming concepts, including functions, loops, file handling, CSV reading, dictionaries, conditional statements, and user input.

The application uses only Python's built-in standard library. No third-party packages are required.

## 2. Project Features

- Load expense records from a CSV file.
- Convert expense amounts from strings to floating-point numbers.
- Display all recorded expenses.
- Calculate the overall spending total.
- Calculate spending totals by category.
- Find and display the biggest expense.
- Display monthly spending totals.
- Handle invalid menu choices.
- Handle missing or unreadable CSV files.
- Validate CSV headers and expense amounts.
- Display results in neatly formatted terminal columns.

## 3. Project Folder Structure

The project contains the following files and folders:

```text
Expense_Tracker/
│
├── main.py
├── README.md
│
└── data/
    └── expenses.csv
```

### File Descriptions

- **main.py:** Contains the complete Python application, functions, calculations, and interactive menu.
- **README.md:** Provides project information and instructions for running the application.
- **data/expenses.csv:** Stores sample expense records used by the application.

## 4. Requirements

Before running the project, make sure you have:

- Python 3.8 or later installed.
- Visual Studio Code or another code editor (recommended).
- A terminal such as PowerShell, Command Prompt, or the VS Code integrated terminal.

No additional Python packages need to be installed.

## 5. How to Download and Open the Project

1. Download the project ZIP file from the GitHub repository, or clone the repository.
2. If you downloaded a ZIP file, extract it.
3. Open Visual Studio Code.
4. Select **File → Open Folder**.
5. Choose the extracted `Expense_Tracker` folder containing `main.py`.
6. Open the terminal using **Terminal → New Terminal**.

**Important:** Make sure you open the actual project folder containing `main.py`, not its parent folder.

## 6. How to Run the Project

Follow these steps to run the application on your computer.

### Step 1: Open the Project Directory

Open your terminal and navigate to the extracted project folder using the `cd` command.

```bash
cd path/to/Expense_Tracker
```

Replace `path/to/Expense_Tracker` with the actual location of your project folder.

For example, if your project is saved inside another directory, use the path to that directory.

### Step 2: Check the Project Files

Run the following command:

**Windows (PowerShell or Command Prompt):**

```powershell
dir
```

**macOS or Linux:**

```bash
ls
```

You should see:

- `main.py`
- `README.md`
- `data` folder

### Step 3: Run the Python Application

Choose the command according to your operating system.

**Windows:**

```powershell
py main.py
```

Alternatively:

```powershell
python main.py
```

**macOS or Linux:**

```bash
python3 main.py
```

The Personal Expense Tracker menu will appear in the terminal.

**Note:** Run the command from the directory containing `main.py`. If the terminal is in a different directory, navigate to the correct folder first.

## 7. CSV File Format

All expense records are stored in:

```text
data/expenses.csv
```

The CSV file uses the following headers:

```csv
date,category,description,amount
```

### Example CSV Records

```csv
date,category,description,amount
2025-01-03,Food,Weekly groceries,4250
2025-01-05,Transport,Bus and metro fares,650
2025-01-08,Bills,Electricity bill,3800
```

### How the CSV File Works

- **date:** The date of the expense in `YYYY-MM-DD` format.
- **category:** The expense category, such as Food, Bills, or Transport.
- **description:** A short description of the expense.
- **amount:** The numerical amount spent.

The application reads the CSV file using Python's built-in `csv.DictReader`.

The `amount` column is converted to a `float` so that mathematical calculations can be performed correctly.

## 8. Application Menu Options

When the application starts, the following menu is displayed:

```text
======================================
       PERSONAL EXPENSE TRACKER
======================================
1. Show all
2. Totals by category
3. Biggest expense
4. Quit
5. Monthly totals
--------------------------------------
Enter your choice (1-5):
```

### Option 1 – Show All

Displays all expense records with their dates, categories, descriptions, and amounts.

It also calculates and displays the overall spending total.

### Option 2 – Totals by Category

Groups expenses by category and calculates the total amount spent in each category.

### Option 3 – Biggest Expense

Finds and displays the single highest-value expense from the CSV file.

### Option 4 – Quit

Exits the application cleanly and displays a goodbye message.

### Option 5 – Monthly Totals

Groups expenses by month using the first seven characters of the date (`YYYY-MM`).

It displays the total spending for each month and the overall total.

## 9. Python Functions Used

The application is organised into separate functions, with each function performing a specific task.

| Function | Purpose |
|---|---|
| `load_expenses(path)` | Reads expense records from the CSV file and converts amounts to floats. |
| `total_spent(expenses)` | Calculates the overall spending total. |
| `totals_by_category(expenses)` | Groups and calculates spending totals by category. |
| `biggest_expense(expenses)` | Finds the expense with the highest amount. |
| `totals_by_month(expenses)` | Groups and calculates spending totals by month. |
| `display_expense_table(expenses)` | Displays expense records in aligned columns. |
| `display_menu()` | Displays the main application menu. |
| `main()` | Controls the application and handles the menu loop. |

## 10. Error Handling

The application includes error handling for common situations:

- Missing CSV files.
- Unreadable CSV files.
- Incorrect CSV headers.
- Invalid expense amounts.
- Invalid menu selections.
- Empty expense records when finding the biggest expense.

For example, if a user enters an invalid menu choice, the application displays:

```text
Invalid choice. Please enter a number from 1 to 5.
```

The program continues running and allows the user to enter another choice.

## 11. Testing and Expected Results

The application was tested using the provided sample expense records.

The following results were obtained:

- **Overall spending total:** 44,330.00
- **Number of sample expense records:** 20
- **Number of expense categories:** 5
- **Biggest expense:** 5,100.00
- **Monthly totals:** January, February, March, and April 2025.

The category totals and monthly totals both add up to the overall spending total of 44,330.00.

The application also handles invalid menu input and exits cleanly when the user selects option 4.

## 12. Learning Outcomes

By completing this project, the following Python concepts are practised:

- Reading CSV files using `csv.DictReader`.
- Using `with open()` for safe file handling.
- Converting strings into floating-point numbers.
- Creating and calling Python functions.
- Using dictionaries to group and calculate values.
- Using `for` and `while` loops.
- Using conditional statements.
- Formatting terminal output with f-strings.
- Handling common file and input errors.

## 13. Future Improvements

Possible future enhancements include:

- Adding new expenses through the application.
- Editing or deleting existing expense records.
- Adding date-based expense filters.
- Generating expense reports.
- Saving user-entered expenses directly to the CSV file.

## 14. Project Information

- **Project Name:** Personal Expense Tracker
- **Programming Language:** Python
- **Data Storage:** CSV File
- **Interface:** Command-Line Interface (CLI)
- **Project Level:** Beginner
- **Dependencies:** Python Standard Library Only

## 15. Author and Submission

This project was developed as a beginner-level Python programming assignment to practise everyday programming skills such as functions, loops, file handling, dictionaries, and CSV processing.


https://github.com/Noorulain04-bot/Expense_Tracker1

## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5175)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5175


<img width="820" height="1030" alt="sc1" src="https://github.com/user-attachments/assets/fbac7aea-ec42-44df-9f0b-e383edb07b25" />

<img width="710" height="1023" alt="sc2" src="https://github.com/user-attachments/assets/911fb504-4e30-42e1-b383-bebdb3a26b64" />

<img width="687" height="1027" alt="sc3" src="https://github.com/user-attachments/assets/39d94ad1-a14d-4863-810b-29f9c0d526a7" />


---

# Week 2 – Expense Tracker Upgrade

## Project Overview

In Week 2 of the SkillMe Python Internship, the Personal Expense Tracker was upgraded using Object-Oriented Programming (OOP), modular architecture, and improved data handling.

The main goal was to reorganize the existing application, improve code structure, and introduce new expense management features.

## 1. Object-Oriented Programming (OOP)

The application was reorganized using Python classes.

### Expense Class

Created an `Expense` class to represent individual expense records.

It stores:
- Date
- Category
- Description
- Amount

Implemented the `__str__()` method to display expense information in a readable format.

### ExpenseTracker Class

Created an `ExpenseTracker` class to manage expense records.

Its methods include:

- `add_expense()` – Adds a new expense to the collection.
- `show_expenses()` – Displays expense records.
- `total_expenses()` – Calculates overall spending.
- `category_summary()` – Calculates category-wise totals.
- `monthly_summary()` – Calculates monthly spending.
- `biggest_expense()` – Finds the highest-value expense.
- `search_expenses()` – Searches expenses using keywords.

## 2. Modular Code Architecture

The application was divided into separate Python modules to make the code more organized and maintainable.

| File | Responsibility |
|---|---|
| `main.py` | Main menu and user interaction |
| `tracker.py` | Expense and ExpenseTracker classes |
| `storage.py` | CSV loading, saving, and JSON export |
| `data/expenses.csv` | Stores expense records |
| `report.json` | Stores exported category-wise reports |

## 3. Add New Expense

A new menu option was introduced to allow users to add expenses directly through the application.

Features include:
- Entering an expense date.
- Entering a category.
- Adding a description.
- Entering an expense amount.
- Validating user input.
- Saving new expenses to the CSV file.

New expense records are saved permanently and can be loaded again when the application restarts.

## 4. Search Expenses

Added a keyword-based search feature.

- Users can search expenses by description.
- Search is case-insensitive.
- Matching expense records are displayed in a formatted table.
- A message is displayed when no matching records are found.

## 5. Messy CSV Data Handling

Improved CSV loading to handle common real-world data problems.

The application handles:

- Blank CSV rows.
- Missing expense amounts.
- Invalid numeric values such as `abc`.
- Empty date or category fields.
- Extra spaces in CSV values.

Invalid records are skipped instead of stopping the application, and the number of skipped rows is counted.

## 6. JSON Report Generation

Added functionality to export category-wise spending summaries into a JSON file.

- Calculates total spending for each category.
- Uses Python's built-in `json` module.
- Saves the generated report in `report.json`.

## 7. Improved Input Validation & Error Handling

Added validation to improve application reliability.

- Prevents empty required expense fields.
- Checks that expense amounts are valid positive numbers.
- Handles invalid numeric input.
- Handles file-related errors during saving and report export.
- Displays helpful messages for invalid menu choices.

## 8. Technologies & Python Concepts

- Python 3
- Object-Oriented Programming (OOP)
- Classes and Methods
- Modular Programming
- CSV File Handling
- JSON File Handling
- Exception Handling
- Input Validation
- Data Cleaning
- Keyword-Based Searching

## 9. How to Run Week 2

Open the project directory in the terminal and run:

```bash
py main.py
```

## Week 2 Project Status

**Development completed:** The application now includes OOP-based code organization, separate modules, expense creation, keyword searching, CSV data cleaning, input validation, and JSON report generation.

---

*SkillMe Python Internship – Week 2*

<img width="730" height="1027" alt="sc4" src="https://github.com/user-attachments/assets/3f3720b0-6a55-4e35-b5fc-37fd322f1e33" />

<img width="655" height="1036" alt="sc5" src="https://github.com/user-attachments/assets/3220f708-788f-4243-b5d0-d824dd04ca95" />

<img width="630" height="1036" alt="sc6" src="https://github.com/user-attachments/assets/005ffb6b-6772-4a62-a0f1-21dc0b70f66c" />

<img width="725" height="1010" alt="sc7" src="https://github.com/user-attachments/assets/c6b99779-6ac3-48dc-8000-c9d110345669" />

<img width="664" height="961" alt="sc8" src="https://github.com/user-attachments/assets/51926c45-797e-496e-b056-2bb704b071aa" />

## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5175)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5175


## Week 3 – SQLite Database Integration

### 🎯 This Week's Goal

This week, the Expense Tracker was upgraded from CSV-based storage to a SQLite database system.

The main goal was to store expense records in a database, perform SQL queries, generate category-wise and monthly summaries, and manage expenses through command-line commands.

### 📚 What I Learned

- Working with SQLite databases using Python's built-in `sqlite3` module.
- Creating database tables and managing records.
- Writing SQL queries using `INSERT`, `SELECT`, `DELETE`, and `GROUP BY`.
- Using parameterized SQL queries with `?` placeholders.
- Importing existing CSV data into a database.
- Building command-line tools using `argparse`.
- Handling errors and invalid input.

### 🛠️ Features Implemented

**1. SQLite Database (`db.py`)**

- Created a SQLite database named `expenses.db`.
- Automatically creates the `expenses` table if it does not exist.
- Added database functions:
  - `add_expense()` – inserts a new expense.
  - `get_all()` – retrieves all expense records.
  - `totals_by_category()` – calculates category-wise totals using SQL `GROUP BY`.

**2. CSV to SQLite Import**

- Imports existing expense records from `data/expenses.csv`.
- Reuses the Week 2 CSV cleaning logic.
- Skips invalid rows and reports the number of skipped records.
- Prevents duplicate records from being imported again.

**3. Command-Line Interface (`main.py`)**

Added command-line options using Python's `argparse`:

- `import` – imports expenses from a CSV file.
- `summary` – displays total expenses by category.
- `add` – allows users to add a new expense.
- `delete` – deletes an expense using its ID.
- `export` – exports database records to a CSV file.

**4. Monthly Expense Summary**

- Added the `--month` option.
- Displays expense totals for a selected month.
- Uses SQL `WHERE date LIKE ?` to filter records.

**5. Error Handling**

The application handles:
- Missing CSV files.
- Incorrect CSV column names.
- Invalid expense amounts.
- Invalid month formats.
- Database-related errors.

### 💻 How to Run the Project

**Display available commands:**

```bash
py main.py --help
```

**Import CSV data into SQLite:**

```bash
py main.py import data/expenses.csv
```

**View all expense summaries:**

```bash
py main.py summary
```

**View a monthly summary:**

```bash
py main.py summary --month 2025-03
```

**Add a new expense:**

```bash
py main.py add
```

**Delete an expense:**

```bash
py main.py delete 1
```

**Export expenses to CSV:**

```bash
py main.py export --format csv
```

### 📊 Project Structure

```text
Expense_Tracker/
│
├── data/
│   └── expenses.csv
│
├── db.py
├── main.py
├── storage.py
├── tracker.py
├── report.json
├── README.md
└── .gitignore
```

### 🧰 Technologies Used

- Python
- SQLite
- SQL
- CSV
- argparse
- JSON

### 🎉 Outcome

Successfully upgraded the Expense Tracker to use SQLite database storage, with CSV importing, duplicate detection, category-wise summaries, monthly filtering, expense management, and CSV exporting.

The database and original CSV data were verified to contain matching totals.

<img width="1566" height="1005" alt="sc11" src="https://github.com/user-attachments/assets/9e7d5449-387f-4175-ac44-3f649625e0e9" />

<img width="1785" height="1029" alt="sc12" src="https://github.com/user-attachments/assets/1ac189fc-89ef-4928-810a-d3af1a684943" />


## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5175)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5175


## Week 4 — Flask Web Dashboard

### Overview
In Week 4, the Expense Tracker was upgraded into a web-based application using Flask. Users can view expense summaries, browse all expenses, filter expenses by month, and add new expenses through a web form.

### Features Added
- Created a Flask web application using `app.py`.
- Added a dashboard showing total spending and category-wise totals.
- Created an expenses page to display all saved expenses.
- Added month-based expense filtering.
- Created an HTML form to add new expenses.
- Added input validation to prevent invalid or non-positive amounts.
- Connected the web application with the existing SQLite database.
- Added automated tests using pytest.

### How to Run the Web Application

1. Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

2. Start the Flask application:

```bash
py -m flask --app app run
```

3. Open the dashboard in your browser:

`http://127.0.0.1:5000/`

4. Open the expenses page:

`http://127.0.0.1:5000/expenses`

### How to Run Tests

Run the following command:

```bash
py -m pytest -v
```

### Testing Results
- 4 automated tests passed.
- Bad-row cleaning tested.
- Category totals tested.
- Month filtering tested.
- Adding expenses tested.

### Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2
- pytest



<img width="1919" height="982" alt="sc13" src="https://github.com/user-attachments/assets/5b1682d0-5c75-4aa4-87cf-f92552da359a" />

<img width="1916" height="983" alt="sc14" src="https://github.com/user-attachments/assets/e17d0aa6-9809-4b54-a633-65053509d978" />

<img width="1910" height="981" alt="sc15" src="https://github.com/user-attachments/assets/df0d1b51-824b-4c66-aaf1-e56bd9fe61fb" />

<img width="1904" height="967" alt="sc16" src="https://github.com/user-attachments/assets/f517781f-9156-44f7-bffc-fe409f14501c" />

