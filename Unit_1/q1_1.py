# Name: Juhi Kumari
# Roll Number: RU-25-10629
# Unit:1
# Question : 1.1

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Future  6.Exit")
    ch = input("Choice: ")

    if ch == "6":
        break
    elif ch == "5":
        pass 
    elif ch in ["1", "2", "3", "4"]:
        s = input("Enter number: ")
        if not s.isdecimal() or int(s) == 0:
            print("Enter a positive number")
            continue
        n = int(s)

        if ch == "1":
            factors = []
            temp = n
            i = 2
            while temp > 1:
                if temp % i == 0:
                    factors.append(i)
                    temp = temp // i
                else:
                    i = i + 1
            print("Prime factors:", factors)
            print("Prime" if len(factors) == 1 else "Not prime")

        elif ch == "2":
            s = str(n)
            total = 0
            for d in s:
                total += int(d) ** len(s)
            print("Armstrong" if total == n else "Not Armstrong")
            print("Palindrome" if s == s[::-1] else "Not Palindrome")

        elif ch == "3":
            t = input("Enter second number: ")
            if not t.isdecimal() or int(t) == 0:
                print("Enter a positive number")
                continue
            m = int(t)
            a, b = n, m
            while b != 0:
                a, b = b, a % b
            print("GCD:", a)
            print("LCM:", n * m // a)

        elif ch == "4":
            for i in range(1, n + 1):
                print(" " * (n - i), end="")
                for j in range(1, i + 1):
                    print(j, end=" ")
                for j in range(i - 1, 0, -1):
                    print(j, end=" ")
                print()
    else:
        print("Invalid choice")
        continue