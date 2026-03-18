# 1. Print numbers from 1 to 50
for i in range(1, 51):
    print(i)

# 2. Print even numbers from 1 to 100
for i in range(1, 101):
    if i % 2 == 0:
        print(i)

# 3. Print odd numbers from 1 to 100
for i in range(1, 101):
    if i % 2 != 0:
        print(i)

# 4. Multiplication table of 7
for i in range(1, 11):
    print("7 x", i, "=", 7*i)

# 5. Sum of numbers from 1 to 100
total = 0
for i in range(1, 101):
    total += i
print("Sum:", total)

# 6. Reverse from 50 to 1
for i in range(50, 0, -1):
    print(i)

# 7. Count numbers divisible by 3 (1–100)
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Count:", count)

# 8. Squares of 1 to 10
for i in range(1, 11):
    print(i*i)

# 9. Cubes of first 10 numbers
for i in range(1, 11):
    print(i**3)

# 10. Input n and print 1 to n
n = int(input("Enter number: "))
for i in range(1, n+1):
    print(i)

# 11. Print 1 to 20
i = 1
while i <= 20:
    print(i)
    i += 1

# 12. Factorial
n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("Factorial:", fact)

# 13. Reverse a number
num = int(input("Enter number: "))
rev = 0
while num > 0:
    rev = rev*10 + num % 10
    num //= 10
print("Reverse:", rev)

# 14. Count digits
num = int(input("Enter number: "))
count = 0
while num > 0:
    count += 1
    num //= 10
print("Digits:", count)

# 15. Stop input
while True:
    text = input("Enter something (type 'stop' to exit): ")
    if text.lower() == "stop":
        break

# 16. Pattern *
for i in range(1, 5):
    print("*" * i)

# 17. Pattern numbers
for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end="")
    print()

# 18. Multiplication table (1 to 5)
for i in range(1, 6):
    for j in range(1, 11):
        print(i*j, end=" ")
    print()

# 19. A B C pattern
for i in range(3):
    print("A B C")

# 20. 1–9 grid
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()

# 21. Count characters
s = input("Enter string: ")
count = 0
for i in s:
    count += 1
print("Length:", count)

# 22. Count vowels
vowels = "aeiouAEIOU"
count = 0
for i in s:
    if i in vowels:
        count += 1
print("Vowels:", count)

# 23. Count consonants
count = 0
for i in s:
    if i.isalpha() and i not in vowels:
        count += 1
print("Consonants:", count)

# 24. Reverse string (loop)
rev = ""
for i in s:
    rev = i + rev
print("Reverse:", rev)

# 25. Palindrome check
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# 26. First 5 characters
print(s[:5])

# 27. Last 3 characters
print(s[-3:])

# 28. Reverse using slicing
print(s[::-1])

# 29. Every 2nd character
print(s[::2])

# 30. Remove first & last character
print(s[1:-1])

# 31. Sum of list
lst = [10, 20, 30, 40, 50]
print("Sum:", sum(lst))

# 32. Max value
print("Max:", max(lst))

# 33. Min value
print("Min:", min(lst))

# 34. Count elements
count = 0
for i in lst:
    count += 1
print("Count:", count)

# 35. Check element
x = int(input("Enter element to check: "))
if x in lst:
    print("Exists")
else:
    print("Not exists")
    lst = []

# 36. Append 3 elements
lst.append(10)
lst.append(20)
lst.append(30)
print(lst)

# 37. Insert at index
lst.insert(1, 15)
print(lst)

# 38. Remove element
lst.remove(20)
print(lst)

# 39. Reverse without reverse()
rev = []
for i in lst:
    rev = [i] + rev
print("Reversed:", rev)

# 40. Sort without sort()
for i in range(len(lst)):
    for j in range(i+1, len(lst)):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]
print("Sorted:", lst)

