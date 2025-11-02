import requests
import sys

CURRENCIES = {
    'EUR': 'Euro',
    'GBP': 'British Pound',
    'JPY': 'Japanese Yen',
    'CAD': 'Canadian Dollar',
    'AUD': 'Australian Dollar',
    'CHF': 'Swiss Franc',
    'CNY': 'Chinese Yuan',
    'INR': 'Indian Rupee',
    'MXN': 'Mexican Peso',
    'BRL': 'Brazilian Real'
}

def get_exchange_rates():
    """Fetch real-time exchange rates from API"""
    try:
        response = requests.get('https://api.exchangerate-api.com/v4/latest/USD')
        response.raise_for_status()
        data = response.json()
        return data['rates']
    except requests.exceptions.RequestException as e:
        print(f"\nError fetching exchange rates: {e}")
        print("Please check your internet connection and try again.")
        return None

def validate_amount(amount_str):
    """Validate that the input is a positive number"""
    try:
        amount = float(amount_str)
        if amount <= 0:
            print("\nError: Amount must be a positive number.")
            return None
        return amount
    except ValueError:
        print("\nError: Please enter a valid number.")
        return None

def convert_currency(usd_amount, rates):
    """Convert USD to multiple currencies"""
    print(f"\n{'='*60}")
    print(f"Converting ${usd_amount:.2f} USD to other currencies:")
    print(f"{'='*60}")
    
    for currency_code, currency_name in CURRENCIES.items():
        if currency_code in rates:
            converted_amount = usd_amount * rates[currency_code]
            print(f"{currency_name:20} ({currency_code}): {converted_amount:>15,.2f}")
    
    print(f"{'='*60}\n")

def display_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print(" "*15 + "CURRENCY CONVERTER")
    print("="*60)
    print("1. Convert USD to other currencies")
    print("2. Exit")
    print("="*60)

def main():
    """Main program loop"""
    print("\nWelcome to the Currency Converter!")
    print("This tool converts USD to 10 different currencies using real-time rates.")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == '1':
            amount_str = input("\nEnter the amount in USD: ").strip()
            amount = validate_amount(amount_str)
            
            if amount is not None:
                print("\nFetching latest exchange rates...")
                rates = get_exchange_rates()
                
                if rates:
                    convert_currency(amount, rates)
                else:
                    print("Unable to perform conversion at this time.")
        
        elif choice == '2':
            print("\nThank you for using the Currency Converter. Goodbye!")
            sys.exit(0)
        
        else:
            print("\nInvalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
