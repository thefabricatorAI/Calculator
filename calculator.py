#Using a function to define a calculator's functions
#Using While loops to later call out a function named "calculating_function()"
#No imports whatsoever
#I soloed this for a while, got some guidance (didn't seek answers) and learn about commands such as  



def calculating_function():
    while True:
    
        try:
            num1 = float(input("Type down a number "))
            break
        except ValueError:
            print("A REAL NUMBER pls")

    while True:

        operator = input("type down an operator: ")
        if operator in ["+", "-", "*", "**", "/", "//", "%", ]:
            break
        print("pls enter something valid")
            
    while True:
        try:
            num2 = float(input("Type down a number: "))
            break
        except ValueError:
            print("Pls type down a number")

    if operator == "+":
      answer = num1 + num2


    elif operator == "-":
      answer = num1 - num2
    
    elif operator == "//":

        try:
            answer = num1 // num2

        except ZeroDivisionError:
            print("Impossible")
            return
    
    elif operator == "**":
        answer = num1 ** num2

    elif operator == "%":
        try:
            answer = num1 % num2

        except ZeroDivisionError:
            print("Impossible")
            return
        
        
    

    elif operator == "/":
        try:
            answer = num1 / num2

        except ZeroDivisionError:
            print("Impossible")
            return
    
    
    

    elif operator == "*":
      answer = num1 * num2

    else:
      print("Type a real operator")
      return



    
    if answer.is_integer():
        answer = int(answer)

    print(f"{num1} {operator} {num2} = {answer}")


while True:

    main_menu = input("Would you like to perform a calculation? (y/n)")

    if main_menu == ("n"):
        print("Thank you")
        break
    
    elif main_menu == ("y"):
        calculating_function()

    else:
        print("Yes or no? Valid answer pls")
        
        

        



 




