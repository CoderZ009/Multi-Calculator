def main():
    choice = input("1.Simple Calculator.\n2.Simple Interest Calculator.\n3.Compound Interest Calculator.\n4.T.S.A o of Cuboid.\n5.T.S.A of Cube.\n6.T.S.f Cylinder.\n7.Volume of cuboid.\n8.Volume of cube.\n9.Volume of Cylinder.\n10.Square Finder.\n11.Cube Finder.\n12.Power Solver\n13.Speed\n14.Velocity\n15.Acceleration\n16.Meters To Kilometer\n17.Kilometers to Meters\n18.Minutes To Seconds\n19.Seconds To Minutes\n20.Exit\nEnter a Choice(1/2/3/4/5/6/7/8/9/10/11/12/13/14/15/16/17/18/19/20):-")
    if choice=="20":
        exit()
    if choice=="3":
        while True:
            P = float(input("Enter Principal:-"))
            R = float(input("Enter Rate/Interest:-"))
            T = float(input("Enter Time in Years:-"))
            A = P*(pow((1+R/100),T))
            CI= A-P
            print("Compound Interest is", CI, "\nTotal Amount is", A)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")

    if choice=="2":
        while True:
            P = float(input("Enter Principal:-"))
            R = float(input("Enter Rate/Interest:-"))
            T = float(input("Enter Time in Years:-"))
            S=P*R*T/100
            A=S+P
            print("Simple Interest is",S,"\nTotal Amount is",A)
            print("Thank You!")
            Last=input("Let's Do Next!(yes/no):-")
            if Last =="yes":
                continue
            elif Last =="no":
                main()
            else:
                print("Invalid Input we let your answer=yes")

    elif choice =="1":
        # Program make a simple calculator

        # This function adds two numbers
        def add(x, y):
            return x + y


        # This function subtracts two numbers
        def subtract(x, y):
            return x - y


        # This function multiplies two numbers
        def multiply(x, y):
            return x * y


        # This function divides two numbers
        def divide(x, y):
            return x / y


        print("Select operation.")
        print("1.Add")
        print("2.Subtract")
        print("3.Multiply")
        print("4.Divide")

        while True:
            # take input from the user
            choice = input("Enter choice(1/2/3/4): ")

            # check if choice is one of the four options
            if choice in ('1', '2', '3', '4'):
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print(num1, "+", num2, "=", add(num1, num2))

                elif choice == '2':
                    print(num1, "-", num2, "=", subtract(num1, num2))

                elif choice == '3':
                    print(num1, "*", num2, "=", multiply(num1, num2))

                elif choice == '4':
                    print(num1, "/", num2, "=", divide(num1, num2))

                # check if user wants another calculation4
                # break the while loop if answer is no
                next_calculation = input("Let's do next calculation? (yes/no): ")
                if next_calculation == "no":
                    main()
                elif next_calculation == "yes":
                    continue
                else:
                    print("Invalid Input We have let your answer=yes")
            else:
                print("Invalid Input")
    if choice =="4":
        while True:
            L=float(input("Enter Length-" ))
            B=float(input("Enter Breadth-" ))
            H=float(input("Enter Height-" ))
            tsaofcuboid=2*(L*B+B*H+H*L)
            print("T.S.A of cuboid is", tsaofcuboid)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "5":
        while True:
            Side=float(input("Enter Side of Cube:-" ))
            tsaofcube=6*Side*Side
            print("T.S.A of cube is", tsaofcube)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "6":
        while True:
            R=float(input("Enter Radius:-"))
            H=float(input("Enter Height:-"))
            tsaofcylinder=2*22/7*R*(H+R)
            print("T.S.A of Cylinder is", tsaofcylinder)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "7":
        while True:
            L = float(input("Enter Length-"))
            B = float(input("Enter Breadth-"))
            H = float(input("Enter Height-"))
            cuboid = L*B*H
            print("Volume of Cuboid is", cuboid)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "8":
        while True:
            S=float(input("Enter Side of Cube:-"))
            cube=S*S*S
            print("Volume of Cube is", cube)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "9":
        while True:
            R = float(input("Enter Radius:-"))
            H = float(input("Enter Height:-"))
            cylinder=22/7*R*R*H
            print("Volume of Cylinder is", cylinder)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "10":
        while True:
            Numbers=float(input("Enter Number:-"))
            results=Numbers*Numbers
            print("Square of ",Numbers,"is",results)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "11":
        while True:
            Numberc=float(input("Enter Number:-"))
            resultc=Numberc*Numberc*Numberc
            print("Cube of ",Numberc,"is",resultc)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "12":
        while True:
            print("Tip-Use Power=0.5 to find square root")
            Numberp=float(input("Enter Number:-"))
            power=float(input("Enter Power:-"))
            resultp=pow(Numberp,power)
            print("Answer is ",resultp)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "13":
        while True:
            Distance=float(input(print("Enter Distance in meters:-")))
            Time=float(input(print("Enter Time in Second:-")))
            speed=Distance / Time
            print("Speed is ", speed,"m/s")
            print("Thank You!")
            Last=input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "14":
        while True:
            Displacement=float(input(print("Enter Displacement in Meters:-")))
            Time2=float(input(print("Enter Time in Seconds")))
            Velocity=Displacement / Time2
            print("Velocity is ", Velocity,"m/s")
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "15":
        while True:
            fv=float(input(print("Enter Final Velocity in Meters:-")))
            iv = float(input(print("Enter Initial Velocity in Meters:-")))
            time=float(input(print("Enter Time in Seconds:-")))
            Acceleration=(fv - iv) / time
            print("Acceleration is ", Acceleration,"m/s")
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "16":
        while True:
            Meters=float(input(print("Enter Meters:-")))
            Kilometers=Meters / 1000
            print("Kilometers is ", Kilometers)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "17":
        while True:
            Kilometer=float(input(print("Enter Kilometers:-")))
            Meter=Kilometer * 1000
            print("Meters is ", Meter)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "18":
        while True:
            Minutes=float(input(print("Enter Minutes:-")))
            Seconds=Minutes * 60
            print("Seconds is ", Seconds)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
    if choice == "19":
        while True:
            Second=float(input(print("Enter Seconds:-")))
            Minute=Second / 60
            print("Minutes is ", Minute)
            print("Thank You!")
            Last = input("Let's Do Next!(yes/no):-")
            if Last == "yes":
                continue
            elif Last == "no":
                main()
            else:
                print("Invalid Input we let your answer=yes")
main()