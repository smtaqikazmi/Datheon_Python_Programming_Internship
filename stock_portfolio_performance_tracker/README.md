# Stock Portfolio Performance Tracker

## Project Overview
This project is a Python-based Stock Portfolio Performance Tracker. It helps users track their stock investments, calculate portfolio value, and monitor profit or loss.

## Features
- Enter stock ticker symbols.
- Validate stock symbols using the supplied S&P 500 CSV dataset.
- Enter stock purchase prices and share quantities.
- Retrieve stock prices using Yahoo Finance through yfinance.
- Calculate total invested amount.
- Calculate current portfolio value.
- Calculate profit or loss.
- Calculate percentage gain or loss.
- Save portfolio records automatically to a CSV file.

## Technologies Used
- Python 3
- CSV Module
- yfinance Library
- File Handling

## Project Files
- `portfolio.py` – Main Python program.
- `constituents.csv` – S&P 500 stock ticker dataset.
- `portfolio_summary.csv` – Automatically generated portfolio report.
- `README.md` – Project documentation.

## Installation

Install the required library:

```bash
py -m pip install yfinance
```

## How to Run

1. Keep all project files in the same folder.
2. Open the project folder in Visual Studio Code.
3. Open the VS Code terminal.
4. Run the following command:

```bash
py portfolio.py
```

5. Enter the stock ticker, purchase price, and share quantity.
6. Enter `Q` when you want to finish adding stocks.

## Output
The program displays:
- Total invested amount
- Current portfolio value
- Total profit or loss
- Overall percentage gain or loss

The results are saved automatically in `portfolio_summary.csv`.

## Note
Stock prices are retrieved using yfinance and may be delayed. If an online price cannot be retrieved, the program allows manual price entry.

## Author
Python Programming Internship Project

## Task
Task 2 – Stock Portfolio Performance Tracker