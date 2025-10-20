# 1. CASTING DATA TYPES
print("\n===== 1. Casting Data Types =====")

# string -> int
str_numbers = "456"
str_numbers_to_int = int(str_numbers)
print("Before casting :", str_numbers, ", type:", type(str_numbers))
print("After casting  :", str_numbers_to_int, ", type:", type(str_numbers_to_int))

# int -> string
integer = 12345
integer_to_str = str(integer)
print("Before casting :", integer, ", type:", type(integer))
print("After casting  :", integer_to_str, ", type:", type(integer_to_str))

# int -> bool
num_int = 1
print(bool(num_int), type(bool(num_int)))  # True
num_int = 0
print(bool(num_int), type(bool(num_int)))  # False


# 2. COMPARISON OPERATORS
print("\n===== 2. Comparison Operators =====")
print("8 == 8 :", 8 == 8)
print("8 != 9 :", 8 != 9)
print("8 > 9  :", 8 > 9)
print("8 < 9  :", 8 < 9)
print("8 <= 9 :", 8 <= 9)
print("9 >= 9 :", 9 >= 9)


# 3. LOGICAL OPERATORS
print("\n===== 3. Logical Operators =====")
a, b = True, True
print("a and b :", a and b)
print("a or b  :", a or b)
print("not b   :", not b)
print("5 > 6 and 6 < 7 :", 5 > 6 and 6 < 7)


# 4. ARITHMETIC OPERATORS
print("\n===== 4. Arithmetic Operators =====")
e, f = 8, 2
print(f"The sum of e with f is : {e + f}")
print(f"The reduction of e with f is : {e - f}")
print(f"The multiplication of e with f is : {e * f}")
print(f"The quotient of e with f is : {e / f}")
print(f"The remainder of e with f is : {e % f}")
print(f"The power of e of f is : {e ** f}")


# 5. INPUT & OUTPUT
print("\n===== 5. Input & Output =====")
# Catatan: input() akan meminta user mengetik manual di terminal.
# Untuk contoh, kita asumsikan:
name = "Parman"
age = 24
print("Name:", name)
print("Age:", age)

# Berbagai cara print:
print("Hi all! I am", name, "age", age, "years old")   # cara biasa
print(f"Hi all! I am {name} age {age} years old")     # f-string
print("Hi all! I am %s age %d years old" % (name, age))  # format lama

print("="*30)
print("Temperature Calculator Program")
print("="*30)


# 6. CONDITIONALS & EXCEPTION HANDLING
print("\n===== 6. Conditionals & Exception Handling =====")

# GPA Example (pakai try-except)
try:
    your_GPA = 3.85   # contoh nilai
    if 4.0 >= your_GPA >= 3.80:
        print(f"Magna cumlaude! GPA: {your_GPA}")
    elif 3.50 <= your_GPA < 3.80:
        print(f"Cumlaude! GPA: {your_GPA}")
    elif 3.00 <= your_GPA < 3.50:
        print("You've got a stable GPA tho")
    elif your_GPA < 3.0:
        print("You need to improve your GPA")
    else:
        print("Invalid GPA")
except:
    print("Please enter a valid GPA")

# Status code dengan if-elif (kompatibel Python 3.9)
try:
    status_code = 404
    print("Your code means:")
    if status_code == 200:
        print("Success!")
    elif status_code == 400:
        print("Bad Request")
    elif status_code == 401:
        print("Unauthorized")
    elif status_code == 402:
        print("Payment Required")
    elif status_code == 403:
        print("Forbidden")
    elif status_code == 404:
        print("Not Found")
    elif status_code == 500:
        print("Internal Server Error")
    else:
        print("Unknown status code")
except:
    print("Invalid status code")


# Ternary operator
a = 3
b = "Even Numbers" if a % 2 == 0 else "Odd Numbers"
print("Ternary result:", b)


# 7. LOOPS
print("\n===== 7. Loops =====")

# For loop biasa
for i in range(5):
    print(i)

# For loop dengan teks
word = "I want to master data science"
for letter in word:
    print(letter, end=" ")
print()

# Enumerate (menampilkan index dan huruf)
for idx, char in enumerate("Data"):
    print(f"Index {idx}: {char}")

# Loop mundur
for i in range(5, 1, -1):
    print("I want big data's")

# Control flow (continue & break)
for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)

# While loop
count = 0
while count < 4:
    print("Keep the spirits up interns!")
    count += 1
