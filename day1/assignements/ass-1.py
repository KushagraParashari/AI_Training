accounts=[]

while True:

    print("===== banking system=====")
    print("1. create new account")
    print("2. deposit amount")
    print("3. withdraw money")
    print("4. check amount")
    print("5. exit")

    choice= input("enter your choice : ")

    match choice:
        case "1":
            amount = float(input("enter the intial amount(1000):"))
            if(amount>=1000):
                accounts.append(amount)
                print("account create successfully")
                print("account index is ", len(accounts)-1)
                print("current amount : " accounts[index])
            else:
                print("minimum balance should be 1000")

        case "2":
            if not accounts:
                print("no account exist")
            else:
                index=float(input("enter the acount index : "))
                if(0<=index<len(accounts)):
                    amount=float(input("enter deposit amount"))
                    if(amount>0):
                        accounts[index]+=0
                        print("deposit successful")
                        print("current balance", accounts[index])
                    else:
                        print("invalid amount")
                else:
                    print("invalid account index")

        case "3":
            if not accounts:
                print("no account exist")
            else:
                index=int(input("enter the account index"))
                if(0<=index<len(accounts)):
                    amount=float(input("enter withdraw amount"))
                    if(amount<=0):
                        print("invalid amount")
                    elif(amount>accounts[index]):
                        print("insfficient amount")
                    elif(accounts[index]-amount<1000):
                        print("minimum balance of 1000 must be maintained")
                    else:
                        accounts[index]-=amount;
                        print("amount withdraw successful")
                        print("crrent amount :", accounts[index])
                else:
                    print("invalid index")
                    
        case "4":
            if not accounts:
                print("no account exist")
            else:
                index=float(input("enter the acount index : "))
                if(0<=index<len(accounts)):
                    print("current balance: ", accounts[index])
                else:
                    print("invalid account index")

        case "5":
            print("thanks for using the banking system")
            break

         
