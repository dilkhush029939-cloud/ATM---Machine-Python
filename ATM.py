def ATM():
    Balance = 1500
    print("========")
    print("  ATM  !")
    print("========")
    
    Pin = int(input("Enter Pin:"))
    if Pin == 6353:
        print("--ATM OPEN-- ")
        while True:
            
            
            print(" 1 Balance Check!")
            print(" 2 Deposit! ")
            print(" 3 withdraw!")
            print(" 4 Exit!")
        
            choice = input("Choose option:")
            if choice == "1":
                print("Available Balance = ",Balance)
        
            elif choice == "2":
                Deposit = int(input("Kitna Deposit karna hai :"))
                Balance = Balance + Deposit
                print("New Balance = ", Balance)
            elif choice == "3":
                Withdraw = int(input("Kitna Withdraw karna hai :"))
                if Withdraw > Balance:
                    print("insufficient Balance")
                else:
            
                    Balance = Balance - Withdraw
                print("Avlavile Balance =",Balance)
            elif choice == "4":
                print("Thank you for using ATM!")
            break       
    else:
        print("Wrong Pin ") 
        print("Program khatam")  
ATM()        
        
    
    
        
