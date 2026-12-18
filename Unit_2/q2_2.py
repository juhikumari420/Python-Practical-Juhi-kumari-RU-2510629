# Name: Juhi Kumari
# Roll No: RU-25-10629
# Unit: 2
# Question: 2.2

count = 0  
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def list_sum(nums):
    if nums == []:
        return 0
    return nums[0] + list_sum(nums[1:])


def greet(name, msg="Hello"):
    text = msg + " " + name   
    print(text)

while True:
    print("\n1.Recursion  2.Functions  3.Lambda  4.Exit")
    ch = input("Choice: ")

    if ch == "1":
        count += 1
        n = 5
        for i in range(n):
            print("Fibonacci:", fibonacci(i))
        print("Factorial:", factorial(n))
        print("List sum:", list_sum([1, 2, 3, 4, 5]))

    elif ch == "2":
        count += 1
        greet("Juhi")                        
        greet(msg="Welcome", name="Juhi")    
        print("Total operations:", count)

    elif ch == "3":
        count += 1
        nums = list(map(int, input("Enter numbers: ").split()))
        positive = list(filter(lambda x: x >= 0, nums))
        print("Without negatives:", positive)
        print("Evens:", list(filter(lambda x: x % 2 == 0, positive)))
        print("Squares:", list(map(lambda x: x * x, positive)))

    elif ch == "4":
        break

    else:
        print("Invalid choice")