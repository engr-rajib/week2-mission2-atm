set_pin = 1234
balance = 25000
count = 1
req_amount = 0
flag = False
exit = False
thousand_note = 0
hundred_note = 0

while count <= 3 and flag == False:
    print()
    print("---------------------------------")
    print("Welcome to ABCD ATM Service")
    print("---------------------------------")
    print()
    pin = int(input("Enter your PIN: "))
    if pin == set_pin:
        flag = True
        count = 3
    else:
        if count == 3:
            print()
            print("Incorrect PIN")
            print(f"You have {3-count} attempt(s) left.")
            print("Sorry!!! Your card is locked in the machine.")
            print()
            count = count + 1
        else:
            print()
            print("Incorrect PIN. Enter correct PIN.")
            print(f"You have {3-count} attempt(s) left.")
            count = count + 1

count = 1
while exit is False and flag and count <= 3:
    print()
    req_amount = int(input("Enter required amount: BDT "))
    if req_amount <= 0:
        print("You entered an invalid amount. Try again with a valid value.")
        print()
        # count = count + 1
        exit = True
    else:
        if req_amount > balance:
            print(f"You have no sufficient balance. Your balance is BDT {balance}")
            print()
            count = count + 1
        else:
            if req_amount > 20000:
                print("You can withdraw maximum BDT 20000 in a transaction if you have sufficient balance.")
                print()
                count = count + 1
            else:
                if req_amount % 500 != 0:
                    print("You can withdraw an amount which is multiples of 500")
                    print()
                    count = count + 1
                else:
                    thousand_note = req_amount // 1000
                    rest_amount = req_amount - (thousand_note * 1000)
                    if rest_amount > 0:
                        hundred_note = rest_amount // 500
                    else:
                        hundred_note = 0
                    balance = balance - req_amount
                    print()
                    print("--------------------------------")
                    print(f":: Cash Withdrawal Receipt ::")
                    print("--------------------------------")
                    print(f"Note Details:")
                    print(f"1000 x {thousand_note} = BDT {(thousand_note * 1000):.2f}")
                    print(f"500 x {hundred_note} = BDT {(hundred_note * 500):.2f}")
                    print(f"Total withdrawal: BDT {req_amount:.2f}")
                    print("--------------------------------")
                    print(f"Your current balance after this withdrawal is BDT {balance:.2f}")
                    print()
                    chk = input("Do you want to withdraw more money? (y/n): ")
                    if chk == "Y" or chk == "y":
                        exit = False
                        flag = True
                        count = 1
                    else:
                        exit = True
