# Expense Tracker

## Description

- A simple CLI program to track and manage personal expenses
- Users can import transactions made, view their monthly totals & create spending charts 
- All transaction-based data is stored locally in SQLite

## Languages & Technologies used

- Python
- SQLite

## Project requirements

- Python 3.10 or newer
- The packages listed in `requirements.txt`

## Project folder structure

```text
expense-tracker/
├── main.py
├── requirements.txt
├── sample_transactions.csv
├── program_files/
│   ├── categorizer.py
│   ├── charts.py
│   ├── cli.py
│   ├── database.py
│   ├── importer.py
│   ├── models.py
│   └── reports.py
└── README.md
```

## Installation & setup guide

1. Open a terminal in this folder
2. Install the Python packages:

   ```powershell
   py -m pip install -r requirements.txt
   ```

3. Run the program:

   ```powershell
   py main.py
   ```

4. Choose option 1 to import `sample_transactions.csv` or enter your own CSV file path if you have one

## Notes:

- The CSV file requires `date,description,amount` headers
- Dates should use the `YYYY-MM-DD` format
- Spending amounts should be written as negative numbers
