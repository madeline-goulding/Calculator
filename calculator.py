
def userInput(pInputType):
    inputString = 0
    if pInputType == "num":
        inputString = input("Enter Number: ")
    elif pInputType == "op":
        inputString = input("Enter Operation: ")

    if pInputType == "num":
        try:
            return (float(inputString))
        except:
            return userInput("num")
    elif pInputType == "op":
        if inputString[0] in ["+","-","*","/"]:
            return inputString
        else:
            return userInput("op")

def add(num1, num2):
    return num1+num2

def subtract(num1, num2):
    return num1-num2

def multiply(num1, num2):
    return num1*num2

def divide(num1, num2):
    try:
        return num1/num2
    except ZeroDivisionError:
        return "ERROR: Division by zero"

def main():

    num1 = userInput("num")
    operand = userInput("op")
    num2 = userInput("num")

    if operand == "+":
        result = add(num1, num2)
    elif operand == "-":
        result = subtract(num1, num2)
    elif operand == "*":
        result = multiply(num1, num2)
    elif operand == "/":
        result = divide(num1, num2)
    print("Result:", result)

if __name__ == ("__main__"):
    main()
