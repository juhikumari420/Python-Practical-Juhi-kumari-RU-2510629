# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

def calculate(op):
    a = float(input("Enter number: "))

    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError
        return math.sqrt(a)
    if op == "log":
        return math.log(a)
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        return math.tan(math.radians(a))

    b = float(input("Enter second number: "))
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b
    if op == "power":
        return a ** b

history = []
options = ["+", "-", "*", "/", "power", "sqrt", "log", "sin", "cos", "tan"]

while True:
    print("\n+  -  *  /  power  sqrt  log  sin  cos  tan  history  exit")
    op = input("Choice: ")

    if op == "exit":
        break
    elif op == "history":
        print(history)
    elif op not in options:
        print("Invalid choice")
    else:
        try:
            result = calculate(op)
        except ValueError:
            print("Invalid value")
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except OverflowError:
            print("Number too big")
        except NegativeSqrtError:
            print("Negative number ka square root nahi")
        else:
            print("Result:", result)
            history.append((op, result))
        finally:
            print("Audit: operation checked")