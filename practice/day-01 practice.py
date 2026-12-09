1.
print("Name: Pati Mokshagna")
print("Age: 20")
print("Qualification: B.Tech - Computer Science and Engineering")
print("College Name: Malla Reddy Institute of Technology and Science")
print("City: Hyderabad")


2.
# Get student details
name = input("Enter Student Name: ")

# Get marks for five subjects
subject1 = int(input("Enter Subject 1 Marks: "))
subject2 = int(input("Enter Subject 2 Marks: "))
subject3 = int(input("Enter Subject 3 Marks: "))
subject4 = int(input("Enter Subject 4 Marks: "))
subject5 = int(input("Enter Subject 5 Marks: "))

# Calculate total marks
total = subject1 + subject2 + subject3 + subject4 + subject5

# Calculate average marks
average = float(total / 5)
# Display student details
print("\n----- STUDENT MARKS REPORT -----")
print("Student Name: ", name)
print("Subject 1 Marks:", subject1)
print("Subject 2 Marks:", subject2)
print("Subject 3 Marks:", subject3)
print("Subject 4 Marks:", subject4)
print("Subject 5 Marks:", subject5)
print("Total Marks:", total)
print("Average Marks:", average)



3.
# Collect personal details from the user
name = input("Enter Your Name: ")
age = input("Enter Your Age: ")
qualification = input("Enter Your Qualification: ")
college = input("Enter Your College Name: ")
city = input("Enter Your City: ")
email = input("Enter Your Email: ")

# Display formatted profile
print("\n================================")
print("         STUDENT PROFILE")
print("================================")
print("Name          : " + name)
print("Age           : " + age)
print("Qualification  : " + qualification)
print("College Name  : " + college)
print("City          : " + city)
print("Email         : " + email)
print("================================")
print("     Profile Created Successfully!")



4.
# Accept details of five products

name1 = input("Enter Product 1 Name: ")
qty1 = int(input("Enter Quantity: "))
price1 = float(input("Enter Price: "))

name2 = input("\nEnter Product 2 Name: ")
qty2 = int(input("Enter Quantity: "))
price2 = float(input("Enter Price: "))

name3 = input("\nEnter Product 3 Name: ")
qty3 = int(input("Enter Quantity: "))
price3 = float(input("Enter Price: "))

name4 = input("\nEnter Product 4 Name: ")
qty4 = int(input("Enter Quantity: "))
price4 = float(input("Enter Price: "))

name5 = input("\nEnter Product 5 Name: ")
qty5 = int(input("Enter Quantity: "))
price5 = float(input("Enter Price: "))

# Calculate individual product costs

cost1 = qty1 * price1
cost2 = qty2 * price2
cost3 = qty3 * price3
cost4 = qty4 * price4
cost5 = qty5 * price5

# Calculate final bill amount

total = cost1 + cost2 + cost3 + cost4 + cost5

# Display shopping bill

print("\n==============================================")
print("               SHOPPING BILL")
print("==============================================")
print("Product\t\tQuantity\tPrice\tAmount")
print("----------------------------------------------")

print(name1, "\t\t", qty1, "\t\t", price1, "\t", cost1)
print(name2, "\t\t", qty2, "\t\t", price2, "\t", cost2)
print(name3, "\t\t", qty3, "\t\t", price3, "\t", cost3)
print(name4, "\t\t", qty4, "\t\t", price4, "\t", cost4)
print(name5, "\t\t", qty5, "\t\t", price5, "\t", cost5)

print("----------------------------------------------")
print("Final Bill Amount: Rs.", total)
print("==============================================")
print("       Thank You! Visit Again!")






5.
# Collect employee details
emp_id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
department = input("Enter Department: ")
basic_salary = float(input("Enter Basic Salary: "))

# Calculate HRA and DA
hra = basic_salary * 20 / 100
da = basic_salary * 10 / 100

# Calculate Gross Salary
gross_salary = basic_salary + hra + da

# Display Employee Salary Details
print("\n====================================")
print("       EMPLOYEE SALARY DETAILS")
print("====================================")
print("Employee ID    :", emp_id)
print("Employee Name  :", name)
print("Department     :", department)
print("------------------------------------")
print("Basic Salary   : Rs.", basic_salary)
print("HRA (20%)      : Rs.", hra)
print("DA (10%)       : Rs.", da)
print("------------------------------------")
print("Gross Salary   : Rs.", gross_salary)
print("====================================")



6.

# Function to calculate area of rectangle
def calculate_area(length, width):
    area = length * width
    return area

# Accept input from user
length = float(input("Enter the length of rectangle: "))
width = float(input("Enter the width of rectangle: "))

# Function calling
result = calculate_area(length, width)

# Display result
print("\n----- RECTANGLE AREA -----")
print("Length:", length)
print("Width:", width)
print("Area of Rectangle:", result)







