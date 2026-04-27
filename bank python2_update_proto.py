# Dear user, if you are reading this, let me introduce you to my banking app sample prototype
# this prototype contains user information stored in a dictionary, a login process function, a display of user's personal info, and a transaction function between user's accounts
# I am looking to improve this program and expand it in the future, as of now, this is all I have in it. hope you enjoy it.
# if you want to share a feedback, please send an email to me or a message through my github account, I am more than happy to hear from you.
# the prototype was inspired by the Arab Bank website and mobile application (Arabi Mobile), somw of the functions include arabic words written in english.

#  User Data sample.
# in a real app, this would come from the database that belongs to the bank itself that is provided by customers when they make an acconut
user_data = {
    "username": "zaidaldasouqi",
    "password": "Pringles@1234",
    "main_account_balance": 180.740,
    "tawfeer_account_balance": 196.000,
    "bank_points": 200
}

def login():
    print("Welcome to the Ebank! Please login to proceed")

    while True:
        username_input = input("Enter your username: ")
        if not username_input:
            print("Username can't be empty. Please try again.")
        
        elif username_input == user_data["username"]:
            break 
        
        else:
            print("Incorrect username. Please try again.")

    while True:
        password_input = input("Now please enter the password: ")
        
        if not password_input:
            print("Password can't be empty. Please try again.")
        
        elif password_input == user_data["password"]:
            print("Login successful!\n")
            break 
        else:
            print("Incorrect password. Please try again.")


def display_balances(main_balance, etawfeer_balance, points):
    """this prints out the user information !"""
    print("*** USER ACCOUNT SUMMARY ***")
    print(f"Main account balance: ${main_balance:.2f}")
    print(f"Tawfeer account balance: ${etawfeer_balance:.2f}")
   
    #Points system, similar to Arabi Points, it is a bank loyalty system that rewards customers with points based on their daily-basis banking interactions on credit/debit card.
    # Assuming 1 point = $0.05
    points_value = points * 0.05
    print(f"You have {points} points in your account, which equals to: ${points_value:.2f}\n")


def transfer_money(main_balance, etawfeer_balance):
    print("FROM which account you want to take the money?")
    from_account = input("Choose between Main or Tawfeer: ").strip().lower()

    print("TO which account you want the money to be transferred?")
    to_account = input("Choose between Main or Tawfeer:").strip().lower()

    if from_account == to_account:
        print("OOPS! you can't tansfer money through the same account, returning to main menu.")
        return main_balance, etawfeer_balance


    try:
        amount = float(input("Please enter the amount of money to transfer: $"))
        if amount <= 0:
            print("You cannot tranfer negative amount of money, please try again.")
            return main_balance, etawfeer_balance
    except ValueError:
        print("Invalid input, please enter a number. Returning to main menu.")
        return main_balance, etawfeer_balance # the original balance is returned.


    if from_account == "main" and to_account == "tawfeer":
        if amount > main_balance:
            print("Insufficient funds in Main account, Tranfer couldn't be done.")
        else:
            main_balance -= amount
            etawfeer_balance += amount
            print(f"Money is successfully transferred, ${amount:.2f} from the main account to the tawfeer account.")
    
    elif from_account == "tawfeer" and to_account == "main":
        if amount > etawfeer_balance:
            print("Insufficient funds in tawfeer account.")
        else:
            etawfeer_balance -= amount
            main_balance += amount
            print(f"Money is successfully transferred, ${amount:.2f} from the tawfeer account to the main account.")
            
    else:
        print("INVALID account selection, please enter either MAIN or TAWFEER.")
    return main_balance, etawfeer_balance


# Main application loop.
def main():
    login()
    while True:
        main_bal = user_data["main_account_balance"]
        etawfeer_bal = user_data["tawfeer_account_balance"]
        points = user_data["bank_points"]
        
        display_balances(main_bal, etawfeer_bal, points)
        print("Dear user, what would you like to do?")
        print("1. transfer money between your accounts?")
        print("2. exit the app?")
        
        choice = input("Please enter your choice, 1 or 2?").strip()
        
        if choice == '1':
            new_main_bal, new_etawfeer_bal = transfer_money(main_bal, etawfeer_bal)
            user_data["main_account_balance"] = new_main_bal
            user_data["tawfeer_account_balance"] = new_etawfeer_bal
            print("\n")
            
        elif choice == '2':
            print("thank you for your time, until the next time!")
            break
            
        else:
            print("INVALID, please enter either 1 or 2.\n")
if __name__ == "__main__":
    main()