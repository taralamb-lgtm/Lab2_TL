#Helper Functions

import matplotlib.pyplot as plt

from os import system, name

# Function to Clear the Screen
def clear_screen() -> None:
    if name == "nt": # User is running Windows
        _ = system('cls')
    else: # User is running Linux or Mac
        _ = system('clear')

# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    stock_list.sort(key=lambda s: s.symbol.upper())

# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for s in stock_list:
        s.DataList.sort(key=lambda d: d.date)

# Function to create stock chart
def display_stock_chart(stock_list,symbol):
    stock = next((s for s in stock_list if s.symbol==symbol), None)
    if not stock or not stock.DataList:
        print("No stocks found"); return
    date = [d.date for d in stock.DataList]
    price = [d.close for d in stock.DataList]
    plt.plot(date,price)
    plt.title(symbol.upper())
    plt.xlabel("Date"); plt.ylabel("Price")
    plt.show()