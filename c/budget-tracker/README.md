# Budget Tracker (C)

A small command-line budget tracker written in C.

It loads entries from `finances.txt`, lets you view/sort entries, add income/expense items, modify entries, and filter by month. Changes are saved back to `finances.txt`.

## Features
- Load and save entries using a simple `|`-delimited text format
- Display all entries in a table
- Sort by ID, date, amount, or description
- Add a new income/expense entry (auto-increment ID)
- Modify an entry (date or amount)
- Filter entries by month (YYYY + 1-12)
- Expense distribution summary (income vs expenses, needs vs wants)

## Build and run

### macOS / Linux
```bash
make
./budget_tracker
```

### Windows (WSL recommended)
This project is built with GCC and a simple Makefile. The easiest way on Windows is to run it in WSL:
```bash
make
./budget_tracker
```

If you use MinGW, you can still run `make` if it is installed, or compile directly:
```bash
gcc -Wall -Wextra -Wpedantic -std=c11 -O2 -o budget_tracker main.c budget.c data.c ordering.c utils.c
```

## Data format (`finances.txt`)
Each line:
```
id|YYYY-MM-DD|income|Category|Description|amount
```
Example:
```
100|2025-12-01|income|Paycheck|Part-time job|350.00
101|2025-12-02|expense|Needs|Groceries|52.35
102|2025-12-03|expense|Wants|Coffee|4.50
```

Notes:
- `type` must be `income` or `expense`
- `Category` is free-form. The “Needs/Wants” breakdown is computed only for expenses where category equals `Needs` or `Wants` (case-insensitive).

## Why this exists
This project is meant to demonstrate C fundamentals: structs, dynamic memory, file I/O, input validation, and sorting with `qsort`.
