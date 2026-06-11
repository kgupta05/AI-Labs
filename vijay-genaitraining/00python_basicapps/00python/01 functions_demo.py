# Define function get_weather that takes in location as input parameter and
# returns the weather as a string
def get_weather(location):
    return f"Sunny, 25°C in {location}"

# Define function get_stock_price that takes in company nanme as input parameter and
# returns the stock price as a numeric value
def get_stock_price(company_name):
    return f"{company_name} stock: Rs 1150.75"

def main():
    print(get_weather("Mumbai"))
    print(get_stock_price("TCS"))

if __name__ == "__main__":
    main()

#     Explanation of Code - Optimized tool selection## Explanation

# This file defines two simple functions and then runs them when the script is executed directly.

# - `get_weather(location)`  
#   - Takes a `location` string.
#   - Returns a string like `"Sunny, 25°C in Mumbai"`.

# - `get_stock_price(company_name)`  
#   - Takes a company name string.
#   - Returns a string like `"TCS stock: Rs 1150.75"`.

# - `main()`  
#   - Calls `get_weather("Mumbai")` and prints its result.
#   - Calls `get_stock_price("TCS")` and prints its result.

# - `if __name__ == "__main__":`  
#   - This checks whether the file is being run directly, not imported as a module.
#   - If so, it calls `main()`.

# So when you run `01 functions_demo.py`, it prints the weather and stock-price strings.