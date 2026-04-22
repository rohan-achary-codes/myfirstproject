# step1: create functions

def add(num1,num2):
    return num1+num2

def substract(num1,num2):
    return num1-num2

def multiply(num1,num2):
    return num1*num2

def divide(num1,num2):
    return num1/num2

def average(num1,num2):
    return (num1+num2)/2

#step2: user input

print("Operations available:\n"\
      "1. Addition\n"\
      "2. Substraction\n"\
      "3. Multiply\n"\
      "4. Division\n"\
      "5. Average\n")

select = int(input("Select any operation (1 to 5):"))

number1=int(input("Enter first number:"))
number2=int(input("Enter second number:"))

#step3 print the result

if select==1:
    print(number1,"+",number2,"=", add(number1,number2))

elif select==2:
    print(number1,"-",number2,"=", substract(number1,number2))

elif select==3:
    print(number1,"*",number2,"=", multiply(number1,number2))

elif select==4:
    print(number1,"/",number2,"=", divide(number1,number2))

elif select==5:
    print("(",number1,"+",number2,")","/","2","=", average(number1,number2))

else:
    print("Invalid operation, Please select again!")
