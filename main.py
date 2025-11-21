
import random


def spin_row():
    symbols = ['🌹','🎶','❤','🎉']
    return [random.choice(symbols) for _ in range(3)]


def print_row(row):
    print("|".join(row))

def print_payout():
    pass

def get_payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🌹':
            return bet*3
        elif row[0] == '🎶':
            return bet * 3
        elif row[0] == '❤':
            return bet * 3 
        elif row[0] == '🎉':
            return bet * 3 
    return 0    

def remove_cash():
    pass


def main():
    balance = 100
    
    print("...........welcome to the slot machine.........")
    print("symbols:   '🌹','🎶','❤','🎉'" )
    
    while balance > 0:
        print(f"current balance:{balance}")
        bet = input("place the bet:")
        
            
        
        if not bet.isdigit():
            print("please a valid number")
            continue
        bet = int(bet)
    
        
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