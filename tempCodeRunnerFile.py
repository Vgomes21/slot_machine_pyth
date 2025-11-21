import random


def spin_row():
    symbols = ['Rose','Music','Heart','Party']
    return [random.choice(symbols) for _ in range(3)]


def print_row(row):
    print("|".join(row))

def print_payout():
    pass

def get_payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == 'Rose':
            return bet*3
        elif row[0] == 'Music':
            return bet * 3
        elif row[0] == 'Heart':
            return bet * 3 
        elif row[0] == 'Party':
            return bet * 3 
    return 0    

def remove_cash():
    pass

# ←←← NEW FUNCTION ADDED HERE (only this) ←←←
def add_money(balance):
    print("\n=== ADD MONEY ===")
    amount = input("How much do you want to add? $")
    if amount.isdigit():
        balance += int(amount)
        print(f"Added ${amount}! New balance: ${balance}\n")
    else:
        print("Invalid amount, nothing added.\n")
    return balance
# ←←← END OF NEW FUNCTION ←←←


def main():
    balance = 100
    
    print("...........welcome to the slot machine.........")
    print("symbols:   'Rose','Music','Heart','Party'" )
    
    while balance > 0:
        print(f"current balance:{balance}")
        
        # ←←← ONLY THIS PART CHANGED A LITTLE ←←←
        user_input = input("place the bet (or type 'add' to add money): ")
        
        if user_input == "add":              # ← new line
            balance = add_money(balance)     # ← new line
            continue                         # ← new line
        # ←←← END OF CHANGE ←←←
        
            
        
        if not user_input.isdigit():
            print("please a valid number")
            continue
        bet = int(user_input)
    
        
        if bet > balance:
            print("funds less")
            continue

            
        if bet <= 0:
            print("you need to place a bet")
            continue
        
        
        balance -= bet
        

        row = spin_row() 
        print("spinning..\n")
        print_row(row) 
        
        
        payout = get_payout(row,bet)
        
        
        balance += payout 
        
        if payout > 0:
            print("you won")
        else:
            print("you lost")
                
            
            
    

    
    
    
    
if __name__ == '__main__':
    main()
