try :
    a= int(input("enter first number: "))
    b= int(input("enter second number: "))
    print("which kind of operation do want\npress + for addition\npress - for subtraction\npress * for multiplication\n press / for division")
    o= input("operation :")
    match o:
          case "+" :
            print(f"addition is {a + b}")
          case "-" :
            print(f"subtraction is {a - b}")
          case "*" :
            print(f" multiplication is {a * b}")
          case "/" :
            print(f"division is {a / b}")

   

except Exception as e:
      print("entered value is incorect")
   
 