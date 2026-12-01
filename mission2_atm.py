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
    print("Welcome ABCD ATM Service")
    print("---------------------------------")
    pin = int(input("Enter your pin: "))
    if pin == set_pin:
        flag = True
        count = 3
    else:
        if count == 3:
            print("Sorry! Your card is locked in the machine.")
            count = count + 1
        else:
            print(f"Enter correct pin. You have {3-count} attempt(s) ")
            count = count + 1

count = 1
while exit is False and flag and count <= 3:
    req_amount = int(input("Enter required amount: BDT "))
    if req_amount > balance:
        print(f"You cannot withdraw more than {balance}")
        print()
        count = count + 1
    else:
        if req_amount > 20000:
            print(
                "You can withdraw maximum BDT 20000 in a transaction if you have enough balance.")
            print()
            count = count + 1
        else:
            if req_amount % 500 != 0:
                print("You can withdraw an amount which is multiples of 500")
                print()
                count = count + 1
            else:
                if req_amount <= 0:
                    print("You entered an invalid amount.")
                    print()
                    count = count + 1
                else:
                    thousand_note = req_amount // 1000
                    rest_amount = req_amount - (thousand_note * 1000)
                    if rest_amount > 0:
                        hundred_note = rest_amount // 500
                    else:
                        hundred_note = 0
                    print(f"{thousand_note}, {hundred_note}")
                    exit = True