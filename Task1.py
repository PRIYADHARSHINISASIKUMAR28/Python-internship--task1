# PYTHON INTERNSHIP TASK 1
# All Programs in One File

print("----- PYTHON MINI PROJECTS -----")

# 1. Sum of Two Numbers
print("\n1. Sum of Two Numbers")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

sum = a + b

print("Sum =", sum)


# 2. Odd or Even Checker
print("\n2. Odd or Even Checker")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. Factorial Calculation
print("\n3. Factorial Calculation")

num = int(input("Enter a number: "))

fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)


# 4. Fibonacci Sequence
print("\n4. Fibonacci Sequence")

n = int(input("How many numbers: "))

a = 0
b = 1

for i in range(n):
    print(a)

    c = a + b
    a = b
    b = c


# 5. String Reverse
print("\n5. String Reverse")

text = input("Enter a string: ")

reverse = text[::-1]

print("Reversed String =", reverse)


# 6. Palindrome Check
print("\n6. Palindrome Check")

text = input("Enter a word: ")

reverse = text[::-1]

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 7. Leap Year Check
print("\n7. Leap Year Check")

year = int(input("Enter year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 8. Armstrong Number
print("\n8. Armstrong Number")

num = int(input("Enter a number: "))

order = len(str(num))

sum_val = 0

temp = num

while temp > 0:
    digit = temp % 10
    sum_val = sum_val + digit ** order
    temp = temp // 10

if num == sum_val:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
