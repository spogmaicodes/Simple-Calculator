while True:
    
    print("\n Simple Calculator")
    print("\n 1. Addition.")
    print(" 2. Subtraction.")
    print(" 3. Multiplication.")
    print(" 4. Division.")
    print(" 5. Exit.")

    choice=int(input("\n Enter choice (1, 2, 3, 4, 5): "))

    if choice == 5:
        print("Thankyou!")
        input("Press Enter to exit.")
        break

    if choice not in (1,2,3,4):
        print("Invalid Choice!")
        continue
        
    num=[]

    how_many=int(input("\n How many numbers?: "))

    for i in range(how_many):
        number=int(input(" Enter number: "))
        num.append(number)
        
    #addition

    if choice==1:
        total=0

        for number in num:
            total += number

        print("\n Result:", total)

    #subtraction

    elif choice==2:
        total=num[0]

        for i in range(1, len(num)):
            total -= num[i]

        print("\n Result:", total)

    #multiplication

    elif choice==3:
        total=1

        for number in num:
            total*=number

        print("\n Result:", total)

    #division

    elif choice==4:
        total=num[0]

        for i in range(1, len(num)):
            if num[i]==0:

                print("\n Error: Cannot divide by zero.")
                break
            
            total/=num[i]
            
        else:
            print("\n Result:", total)
