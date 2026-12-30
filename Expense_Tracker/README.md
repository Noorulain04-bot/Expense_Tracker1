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

