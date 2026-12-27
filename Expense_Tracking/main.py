from datetime import datetime
import requests

valid_currencies =["AED", "AFN", "ALL", "AMD", "ANG", "AOA", 
                "ARS", "AUD", "AWG", "AZN", "BAM", "BBD", "BDT", "BGN", "BHD", "BIF", "BMD", "BND", "BOB", "BRL", "BSD", "BTN",
                "BWP", "BYN", "BZD", "CAD", "CDF", "CHF", "CLP", "CNY", "COP", "CRC", "CUP", "CVE", "CZK", "DJF", 
                "DKK", "DOP", "DZD", "EGP", "ERN", "ETB", "EUR", "FJD", "FKP", "GBP", "GEL", "GHS", "GIP", "GMD", "GNF", "GTQ", "GYD", "HKD", "HNL", 
                "HTG", "HUF", "IDR", "ILS", "INR", "IQD", "IRR", "ISK", "JMD", "JOD", "JPY", "KES", "KGS", "KHR", "KMF", "KPW", "KRW", "KWD", "KYD", 
                "KZT", "LAK", "LBP", "LKR", "LRD", "LSL", "LYD", "MAD", "MDL", "MGA", "MKD", "MMK", "MNT", "MOP", "MRU", "MUR", "MVR", "MWK", "MXN", 
                "MYR", "MZN", "NAD", "NGN", "NIO", "NOK", "NPR", "NZD", "OMR", "PAB", "PEN", "PGK", "PHP", "PKR", "PLN", "PYG", "QAR", "RON", "RSD", "RUB", 
                "RWF", "SAR", "SBD", "SCR", "SDG", "SEK", "SGD", "SHP", "SLE", "SOS", "SRD", "SSP", "STN", "SVC", "SYP", "SZL", "THB", "TJS", "TMT", "TND", "TOP", 
                "TRY", "TTD", "TWD", "TZS", "UAH", "UGX", "USD", "UYU", "UZS", "VES", "VND", "VUV", "WST", "XAF", "XCD", "XCG", "XOF", "XPF", "YER", "ZAR", "ZMW", "ZWG"]

expenses = []
def main_menu():
    while True:
        print('*' * 85)
        print(f"{'SMART EXPENSE TRACKER':>55}")
        print('*' * 85)

        print(f"1. Add Expenses")
        print(f"2. View expenses")
        print(f"3. View total expenditure")
        print(f"4. View expenses by category")
        print(f"5. View highest expense")
        print(f"6. Delete expense")
        print(f"7. Exit")

        choice = input((f"Select an option(1-7): ")).strip()
        if choice == "1":
            add_expenses()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_total_expenditure()
        elif choice == "4":
            #view_expense_category()
            pass
        elif choice == "5":
            #view_highest_expense()
            pass
        elif choice =="6":
            #delete_expense()
            pass
        elif choice == "7":
            print(f"Exiting the application...")
            break
        else:
            print("Invalid choice. Please try again. Select an option(1-7). ")

#Return exits the function, break exits the current loop
def add_expenses():
    today = datetime.today().strftime("%Y-%m-%d")
    while True:
        expense_name = input("Enter the name of the expense you want to record(Name must describe the expense): ").strip().upper()
        #checks if any of the characters from the input contains at least a letter
        if expense_name and len(expense_name) <= 50 and any(char.isalpha() for char in expense_name):
            break
        else:
            print("Expense name shouldn't be empty or be more than 50 characters and must contain at least a letter. Please try again.")
    while True:
        expense_amount = input(f"Enter the amount spent on {expense_name}: ").strip()
        try:
            if expense_amount and expense_amount.replace(".", "", 1).isdigit() and len(expense_amount) <= 10 and float(expense_amount) > 0:
                expense_amount = float(expense_amount)
                """f strings doesn't only work with print or input statements, but it helps you 
                add two values in a variable together.I tried using the + sign but then an error was 
                thrown saying unsupported operand. I then converted expense amount to string, but I was getting 
                some errors so I changed the position of that and still got errors and that got me thinking about f strings.
                """
                #I was trying to set validations for the currency and I wanted it to be such that if the user enters a wrong currency it'd go back and ask that question again but I was having trouble with it.Te position of the variable was wrong, so using a while loop didn't produce the expected result.
                while True:
                    currency = input("Enter the currency your expense amount is in(eg. rwf): ").strip().upper()
                    if currency and len(currency) <= 5 and any(char.isalpha() for char in currency) and currency in valid_currencies:
                        #expense_currency_amount = (f"{expense_amount} {currency}")
                        break
                    else:
                        print("The currency should be less than 5 characters and be a valid currency eg. rwf. Please try again.")

                break
        except ValueError:
            pass
        #expense_currency_amount = str(expense_amount) + currency
        print("Expense amount shouldn't be empty or be more than 10 characters and must only contain positive numbers. Please try again.")
    while True:
        expense_category = input("Enter the category your expense falls into(eg. grocery): ").strip().upper()
        if expense_category and len(expense_category) <= 50 and any(char.isalpha() for char in expense_category):
            break
        else:
            print("Expense category shouldn't be empty or be more than 50 characters and must contain at least a letter. Please try again.")
    while True:
        valid_date = None
        purchase_date = input(f"Enter the purchase date of your expense(YYYY-MM-DD or DD-MM-YYYY) or press Enter to record today's date: ").strip()
        if purchase_date == "":
            valid_date = today
            print(valid_date)
            break
        else:            
            for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
                try:
                    valid_date = datetime.strptime(purchase_date, fmt).strftime("%Y-%m-%d")
                    break
                except ValueError:
                    continue
            if valid_date is not None:
                    print(valid_date)
                    break
        
        print("Invalid date. The format should be YYYY-MM-DD or DD-MM-YYYY. Please try again.")
    expense_dict = {
        "Expense name": expense_name,
        "Expense amount": expense_amount,
        "Expense currency": currency,
        "Expense category": expense_category,
        "Purchase date": valid_date
    }
    expenses.append(expense_dict)

    print(f"--------------------Your Expense Summary--------------------\n")
    print("Expense name | Amount | Category | Purchase date")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['Expense name']} | {expense['Expense amount']} {expense['Expense currency']} | {expense['Expense category']} | {expense['Purchase date']}")
    print(f"\nExpenses recorded successfully.")

    
def view_expenses():
    if not expenses:
        print("No expense(s) has been recorded. Choose menu option 1 to add an expense to be be able to view it.")
    else:
        print(f"--------------------Your Expense Summary--------------------\n")
        print("Expense name | Amount | Category | Purchase date")
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. {expense['Expense name']} | {expense['Expense amount']} {expense['Expense currency']} | {expense['Expense category']} | {expense['Purchase date']}")
            
    print(f"\nPress Any key to go back to the main menu. ")
    #I added a check here for empty strings, so it'd go back to the main menu if the variable was empty but apparently that isn't necessary because it's the end of the function, so it'd return anyway.
    print("Returning to main menu...")

def view_total_expenditure():
    print("You are about to see the total of all your expenses.")
    no_of_currencies = set()
    if expenses:
        orig_total_expenses = 0
        conv_total_expenses = 0
        original_amount = []
        converted_amounts = []
        for value in expenses:
            no_of_currencies.add(value['Expense currency'])
            #print(f"{value['Expense currency']}") 
            #print(no_of_currencies)
        #print(f"Original currency: {original_currency}")
        if len(no_of_currencies) == 1:
            original_currency = next(iter(no_of_currencies))
            to_currency = original_currency
            print("Great! All your expenses are in one currency. We can begin calculating your total expenses but we've one question...")
            #I kept getting invalid choice type y/n and I was racking my brain only to realize I put .upper() instead of .lower()
            user_choice = input("Would you like to convert all your expenses into another currency so you can get that total too?(y/n) ").strip().lower()
            if user_choice in ('y', 'yes'):
                to_currency = input("What currency do you want to convert all your expenses to? ").strip().upper()
                while True:
                    if not to_currency in valid_currencies:
                        print("The currency should be less than 5 characters and be a valid currency eg. rwf. Please try again.")
                        to_currency = input("What currency do you want to convert all your expenses to? ").strip().upper()
                    else:
                        break
                if to_currency != original_currency:
                    print(f"\nYour expense currency will be converted from {original_currency} to {to_currency} as well.\n")
                    try:
                        response = requests.get(f"https://api.frankfurter.dev/v2/rate/{original_currency}/{to_currency}", timeout=10)
                        response.raise_for_status()
                        #if response.status_code == 200:
                        data = response.json()
                    except requests.exceptions.RequestException as e:
                        print(f"Retrieval of exchange rates was unsuccessful: {e}")
                        return
                    for i in expenses:
                        original_amount.append(i["Expense amount"])
                    if not 'rate' in data:
                        print("Couldn't retrieve the exchange rates. Please try again.")
                        return
                    print(f"Today's exchange rate is: {data['rate']}")
                    for value in original_amount:
                        #I was making a mistake here. I was multiplying the rate by the original_amount variable instead of value which represented each value in the original_amount
                        conversion = value * data['rate']
                        converted_amounts.append(conversion)
                    for value in converted_amounts:
                        conv_total_expenses += value
                    for amount in original_amount:
                        orig_total_expenses += amount
                    # else:
                    #     print("Retrieval of exchange rates was unsuccessful. Please try again.")
                    #     return
                else:
                    for value in expenses:
                        original_amount.append(value['Expense amount'])
                    for amount in original_amount:
                        orig_total_expenses += amount
                    # else:
                    #     print("The currency should be less than 5 characters and be a valid currency eg. rwf. Please try again.")
                        


                        
                    # print(f"Original: {original_amount}")
                    # print(F"Converted amounts: {converted_amounts}")
                print(f"--------------------Your Expenditure Summary--------------------\n")
                print("Expense name | Amount | Category | Purchase date")
                for index, expense in enumerate(expenses, start=1):
                    print(f"{index}. {expense['Expense name']} | {expense['Expense amount']} {expense['Expense currency']} | {expense['Expense category']} | {expense['Purchase date']}")           
                print(f"\nYour Total Expenditure.")
                print(f"Original Total:                                                                     {original_currency} {round(orig_total_expenses, 2)}")
                if to_currency != original_currency:
                    print(f"Converted Total:                                                                    {to_currency} {round(conv_total_expenses, 2)}")
                else:
                    print(f"\nYou didn't choose a different currency to convert your expenses to, so all your expenses are in {original_currency}.")


            elif user_choice in ('n', 'no'):
                print(f"--------------------Your Expenditure Summary--------------------\n")
                print("Expense name | Amount | Category | Purchase date")
                for index, expense in enumerate(expenses, start=1):
                    print(f"{index}. {expense['Expense name']} | {expense['Expense amount']} {expense['Expense currency']} | {expense['Expense category']} | {expense['Purchase date']}")           
                for value in expenses:
                    orig_total_expenses += value['Expense amount']
                print(f"\nYou opted not to convert your currency into another one, so all your expenses are in {original_currency}")
                print(f"\nYour Total Expenditure.")
                print(f"Total:                                                                     {original_currency} {round(orig_total_expenses, 2)}")
                #print(f"\nYour Total Expenses are: {orig_curr_total_expenses}")
            else:
                print("Invalid option. Type y/n. Please try again.")
        elif len(no_of_currencies) >= 2:
            print("Some of your expenses are in different currencies, so we have some questions.")
            to_currency = input("What currency do you want all expenses to be in so we can calculate your total expenditure? ").strip().upper()
            print(f"Number of currencies {no_of_currencies}")
            original_currency = next(iter(no_of_currencies))
            print(f"Original currency: {original_currency}")
            while True:
                if to_currency in valid_currencies:
                    break
                else:
                    print("The currency should be a valid currency eg. rwf. Please try again.")
                    to_currency = input("What currency do you want all expenses to be in so we can calculate your total expenditure? ").strip().upper()
            for value in expenses:
                if value['Expense currency'] != to_currency:
                    #I needed to find a way to reduce the number of times the API made a request
                    try:
                        response = requests.get(f"https://api.frankfurter.dev/v2/rate/{value['Expense currency']}/{to_currency}", timeout=10)
                        response.raise_for_status()
                        #if response.status_code == 200:
                        data = response.json()
                    except requests.exceptions.RequestException as e:
                        print(f"Retrieval of exchange rates was unsuccessful: {e}")
                        return
                    if not 'rate' in data:
                        print("Couldn't retrieve the exchange rates. Please try again.")
                        return
                    conversion = value['Expense amount'] * data['rate']
                    converted_amounts.append(conversion)
                else:
                    converted_amounts.append(value['Expense amount'])
            for value in converted_amounts:
                conv_total_expenses += value
            #print(value['Expense currency'], converted_amounts)
            print(f"--------------------Your Expenditure Summary--------------------\n")
            print("Expense name | Amount | Category | Purchase date")
            for index, expense in enumerate(expenses, start=1):
                print(f"{index}. {expense['Expense name']} | {expense['Expense amount']} {expense['Expense currency']} | {expense['Expense category']} | {expense['Purchase date']}")           
            print(f"\nAll your expenses have been converted to {to_currency}")
            print(f"\nYour Total Expenditure.")
            print(f"Total:                                                                     {to_currency} {round(conv_total_expenses, 2)}")


            
            
            #print(f"Total Expenses: {conv_total_expenses}")







                            
                        #original_amount.append(value['Expense amount'])
                    # print(f"Original amounts: {original_amount}")
                    # for currency in no_of_currencies:
                    #     if currency != to_currency:
                    #         try:
                    #             response = requests.get(f"https://api.frankfurter.dev/v2/rate/{original_currency}/{to_currency}", timeout=10)
                    #             response.raise_for_status()
                    #             #if response.status_code == 200:
                    #             data = response.json()
                    #         except requests.exceptions.RequestException as e:
                    #             print(f"Retrieval of exchange rates was unsuccessful: {e}")
                    #             return
                    # #break

    else:
        print("No expenses recorded")
        # elif len(no_of_currencies) >= 2:
        #     pass
        # else:
        #     print("No expense recorded. Choose menu option 1 to add an expense.")
    #             if to_currency and len(to_currency) <= 5 and any(char.isalpha() for char in to_currency) and to_currency in valid_currencies:
    #                 print(to_currency)
    #                 for expense in expenses:
    #                     original_currency = expense['Expense currency']
    #                     original_amount = expense['Expense amount']
    #                     if original_currency != to_currency:
    #                         response = requests.get(f"https://api.frankfurter.dev/v2/rate/{original_currency}/{to_currency}")
    #                         if response.status_code == 200:
    #                             data = response.json()
    #                             converted_amount = original_amount * data["rate"]
    #                             print(converted_amount)
    # # print(converted_amount)


    #         for value in expenses:
    #             total_expenses += value['Expense amount']
    #     elif len(no_of_currencies) >= 2:
    #         print("Your expenses are in different currencies, so we've to ask you some questions.")
    #         user_choice = input("Would you like to convert all your expenses into one currency so you can get the total?(y/n)").strip().lower()
    #         if user_choice == 'y':
    #             """
    #             I need to figure out how to make sure i get the currencies and let the conversion only affect the one that isn't in that currency
    #             For example if there are usd, rwf and eur and the user wants to convert them to usd, I must only convert the ones that aren't already in usd.
    #             And also convert all of them if the currency they want to convert to isn't part of the ones listed with the expenses.
    #             """
    #             to_currency = input("What currency do you want to convert all your expenses to? ")
    #             if to_currency and len(to_currency) <= 5 and any(char.isalpha() for char in to_currency) and to_currency in valid_currencies:
    #                 response = requests.get(f"https://api.frankfurter.dev/v2/rate/usd/eur")
    #                 data = response.json()



    #     print(total_expenses)

            
    #         #break
    # else:
    #     print("No expenses recorded.")
        





# Issue 1: Your to_currency variable might not exist
# Issue 2: Your original total calculation is duplicated
# Checking that rate exists first before attempting to calculate

#An app that allows to to get in touch with somebody unlike whatsapp or phone. It has to be work independent of internet connection and be easily accessible
#Reason - sometimes whatsapp glitches and you can't reach anyone and your phone is dead but your laptop may still be working and you badly want to get in touch with someone


#7





main_menu()

