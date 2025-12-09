# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")

# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")

# Add new stock to track
def add_stock(stock_list):
    clear_screen()
    print("Add Stock ---")
    symbol = input("Enter Stock Symbol: ").upper().strip()
    name = input("Enter Company Name: ").strip()
    shares = float(input("Enter Number of Shares: "))
    stock_list.append(Stock(symbol, name, shares))
    sortStocks(stock_list)
    print("Stocks have been added - thanks")
    input("Press Enter to continue -")
        
# Buy or Sell Shares Menu
def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Return to Manage Stocks")
        option = input("Enter Menu Option: ")

        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)

def find_stock(stock_list, symbol):
    for s in stock_list:
        if s.symbol.upper() == symbol.upper():
            return s
        else:
            continue

# Buy Stocks (add to shares)
def buy_stock(stock_list):
    clear_screen()
    print("Buy Shares ---")
    print("Stock List: [",end="")
    symbol = input("Enter Stock Symbol: ").upper().strip()
    stock = find_stock(stock_list, symbol)
    if stock is None:
        print("Stock not found")
        input("Press Enter to continue -")
        return
    amount = float(input("Enter Amount of Shares: "))
    stock.buy(amount)
    print("Stock has been bought successfully")
    input("Press Enter to continue -")

# Sell Stocks (subtract from shares)
def sell_stock(stock_list):
    clear_screen()
    print("Sell Shares ---")
    symbol = input("Enter Stock Symbol: ").upper().strip()
    stock = find_stock(stock_list, symbol)
    if stock is None:
        print("Stock not found")
        input("Press Enter to continue -")
        return
    amount = float(input("Enter Amount of Shares: "))
    stock.sell(amount)
    print("Stock has been sold")
    input("Press Enter to continue -")

# Remove stock and all daily data
def delete_stock(stock_list):
    clear_screen()
    print("Delete Stock ---")
    symbol = input("Enter Stock Symbol: ").upper().strip()
    before = len(stock_list)
    stock_list[:] = [s for s in stock_list if s.symbol.upper() != symbol.upper()]
    if len(stock_list) < before:
        print("Stock deleted")
    else:
        print("Stock not found")
    input("Press Enter to continue -")


# List stocks being tracked
def list_stocks(stock_list):
    clear_screen()
    print("Stock List---")
    if not stock_list:
        print("There are no stocks to display")
    else:
        for s in stock_list:
            print(s.symbol, s.name, s.shares)
    input("Press Enter to continue -")

# Add Daily Stock Data
def add_stock_data(stock_list):
    clear_screen()
    print("Add Stock Data ---")

    if not stock_list:
        print("No stocks to show - please add stocks first")
        input("Press Enter to continue -")
        return
    symbol = input("Enter Stock Symbol: ").upper().strip()
    stock = find_stock(stock_list, symbol)

    if stock is None:
        print("There is no stock data to display")
        input("Press Enter to continue -")
        return
    date = input("Enter Date (YYYY-MM-DD): ").strip()
    try:
        close = float(input("Enter Close Price: "))
        volume = float(input("Enter Volume: "))
    except ValueError:
        print("Invalid Input")
        input("Press Enter to continue")
        return

    try:
        date_object = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid Date Format")
        input("Press Enter to continue")
        return

    daily = DailyData(date_object, close, volume)
    stock.add_data(daily)
    sortDailyData(stock_list)
    print("Stock Data has been added")
    input("Press Enter to continue")


# Display Report for All Stocks
def display_report(stock_list):
    clear_screen()
    print("Stock Report ---")
    for s in stock_list:
        print(s.symbol, s.name, s.shares)
        if not s.DataList:
            print("No Data")
        else:
            for d in s.DataList:
                print(d.date.strftime("%m/%d/%Y"), "Close:", d.close, "Volume:", d.volume)
        input("Press Enter to continue")

# Display Chart
def display_chart(stock_list):
    print("Stock List: [",end="")
    if not stock_list:
        print("No stocks to show")
        input("Press Enter to continue")
        return
    symbol = input("Enter Stock Symbol for Chart: ").upper().strip()
    display_stock_chart(stock_list, symbol)

# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data")
        print("2 - Load Data")
        print("3 - Retrieve Data from Web")
        print("4 - Import Data from CSV")
        print("0 - Return to Main Menu")
        option = input("Enter Menu Option: ")
        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("Data has been saved")
            input("Press Enter to continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            sortStocks(stock_list)
            sortDailyData(stock_list)
            print("Data has been loaded")
            input("Press Enter to continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)

# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieve Stock Data ---")
    if not stock_list:
        print("No stocks to show")
        input("Press Enter to continue")
        return
    start = input("Enter start date (m/d/y): ")
    end = input("Enter end date (m/d/y): ")
    try:
        count = stock_data.retrieve_stock_web(start,end, stock_list)
        sortDailyData(stock_list)
        print(f"Retrieved {count} records")
        input("Press Enter to continue")
    except Exception as e:
        print("Error", str(e))
    input("Press Enter to continue")

# Import stock price and volume history from Yahoo! Finance using CSV Import
def import_csv(stock_list):
    clear_screen()
    print("Import CSV ---")
    if not stock_list:
        print("Please add stock")
        input("Press Enter to continue")
        return
    symbol = input("Enter Stock Symbol: ").upper().strip()
    filename = input("Enter CSV path: ")
    if not path.exists(filename):
        print("File does not exist")
        input("Press Enter to continue")
        return
    try:
        stock_data.import_stock_web_csv(stock_list, symbol, filename)
        sortDailyData(stock_list)
        print("CSV has been imported")
    except Exception as e:
        print("Error", str(e))
    input("Press Enter to continue")

# Begin program
def main():
    #check for database, create if not exists
    if not path.exists("stocks.db"):
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()