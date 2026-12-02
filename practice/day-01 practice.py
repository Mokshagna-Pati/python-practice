print("Name: Pati Mokshagna")
print("Age: 20")
print("Qualification: B.Tech - Computer Science and Engineering")
print("College Name: Malla Reddy Institute of Technology and Science")
print("City: Hyderabad")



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
