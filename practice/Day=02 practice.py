from tokenize import Number
# 1. Mathematical Operations Calculator 
# Question: Write a Python program to accept two numbers from the user and perform addition, 
# subtraction, multiplication, division, floor division, modulus and exponentiation. Display all the results. 
# Concepts to Use: 
# • Variables 
# • input() function 
# • Type conversion using int() or float() 
# • Arithmetic operators (+, -, *, /, //, %, **) 
# • print() function 


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Exponentiation:", num1 ** num2)



# 2. Number Comparison Program 
# Question: Write a Python program to accept two numbers from the user and compare them. Display 
# whether the first number is greater than, less than or equal to the second number. 
# Concepts to Use: 
# • Variables 
# • User input 
# • Type conversion 
# • Comparison operators (==, !=, >, <, >=, <=) 
# • Boolean values (True, False) 
# • print() function

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print("First number is greater than second number")

elif num1 < num2:
    print("First number is less than second number")

else:
    print("Both numbers are equal")

print("num1 == num2:", num1 == num2)
print("num1 != num2:", num1 != num2)
print("num1 > num2:", num1 > num2)
print("num1 < num2:", num1 < num2)
print("num1 >= num2:", num1 >= num2)
print("num1 <= num2:", num1 <= num2)



# 3. Assignment Operators Demonstration 
# Question: Write a Python program to initialize a variable with a value of 50 and demonstrate all 
# assignment operators. Display the variable value after every operation. 
# Concepts to Use: 
# • Variables 
# • Assignment operator (=) 
# • Addition assignment (+=) 
# • Subtraction assignment (-=) 
# • Multiplication assignment (*=) 
# • Division assignment (/=) 
# • Floor division assignment (//=) 
# • Modulus assignment (%=) 
# • Exponentiation assignment (**=) 
# • print() function

num = 50
print("Initial value:", num)

num += 10
print("After addition (+=):", num)

num -= 5
print("After subtraction (-=):", num)

num *= 2
print("After multiplication (*=):", num)

num /= 5
print("After division (/=):", num)

num //= 2
print("After floor division (//=):", num)

num %= 3
print("After modulus (%=):", num)

num **= 2
print("After exponentiation (**=):", num)


# 4. Student Eligibility Checker 
# Question: Write a Python program to check whether a student is eligible for a scholarship. 
# Conditions: 
# • Student age must be between 18 and 25. 
# • Student percentage must be greater than or equal to 85. 
# • Family annual income must be less than ₹3,00,000. 
# Display whether the student is eligible or not. 
# Concepts to Use: 
# • Variables 
# • User input 
# • Type conversion 
# • Comparison operators 
# • Logical operators (and, or, not) 
# • Boolean expressions 
# • print() function 


