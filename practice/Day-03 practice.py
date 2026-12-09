1
# Accept details from the user
name = input("Enter your full name: ")
city = input("Enter your city: ")
college = input("Enter your college name: ")

# Display the details separately
print("\n--- User Information ---")
print("Full Name: " + name)
print("City: " + city)
print("College Name: " + college)

# Display the length of each string
print("\n--- String Length ---")
print("Length of Name:", len(name))
print("Length of City:", len(city))
print("Length of College Name:", len(college))




2. String Indexing and Slicing Question:
Write a Python program to accept a word from the user and perform the following operations:
• Display the first character.
• Display the last character.
• Display the first three characters.
• Display the last three characters.
• Display the string in reverse order. Concepts to Use:
• String indexing
• Positive indexing
• Negative indexing
• String slicing
• Step value in slicing
• String length using len()


# Accept a word from the user
word = input("Enter a word: ")

# Display the first character
print("First character:", word[0])

# Display the last character
print("Last character:", word[-1])

# Display the first three characters
print("First three characters:", word[:3])

# Display the last three characters
print("Last three characters:", word[-3:])

# Display the string in reverse order
print("Reverse order:", word[::-1])

# Display string length
print("Length of the string:", len(word))



3. String Operations Question: Accept two strings from the user and perform the following operations:
• Join both strings.
• Display both strings with a space between them.
• Repeat the first string five times.
• Display the combined string in uppercase and lowercase. Concepts to Use:
• String concatenation (+)
• String repetition (*)
• upper() method
• lower() method
• Variables
• User input


# Accept two strings from the user
str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

# Join both strings
combined = str1 + str2
print("Joined strings:", combined)

# Display both strings with a space
spaced = str1 + " " + str2
print("Strings with space:", spaced)

# Repeat the first string five times
print("First string repeated 5 times:", str1 * 5)

# Display combined string in uppercase
print("Uppercase:", combined.upper())

# Display combined string in lowercase
print("Lowercase:", combined.lower())




4

# Accept full name from the user
name = input("Enter your full name: ")

# Remove unnecessary leading and trailing spaces
clean_name = name.strip()

# Display name in different formats
print("Cleaned Name:", clean_name)
print("Uppercase:", clean_name.upper())
print("Lowercase:", clean_name.lower())
print("Title Case:", clean_name.title())

# Display number of characters
print("Number of Characters:", len(clean_name))

# Split first name and last name
names = clean_name.split()

print("First Name:", names[0])
print("Last Name:", names[-1])




5

# Accept a sentence from the user
sentence = input("Enter a sentence: ")

# Initialize counters
characters = len(sentence)
words = len(sentence.split())
spaces = sentence.count(" ")
vowels = 0
consonants = 0
digits = 0

# Convert sentence into lowercase
text = sentence.lower()

# Count vowels, consonants and digits
for ch in text:
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1

# Display results
print("\n--- Sentence Analysis ---")
print("Total Characters:", characters)
print("Total Words:", words)
print("Total Spaces:", spaces)
print("Total Vowels:", vowels)
print("Total Consonants:", consonants)
print("Total Digits:", digits)





6

# Accept a paragraph from the user
paragraph = input("Enter a paragraph: ")

# Accept a word to search
search_word = input("Enter the word to search: ")

# Search for the word
if search_word in paragraph:
    print("Word found at index:", paragraph.find(search_word))
else:
    print("Word not found")

# Count occurrences of the word
print("Word Count:", paragraph.count(search_word))

# Accept a replacement word
replace_word = input("Enter the replacement word: ")

# Replace the word
new_paragraph = paragraph.replace(search_word, replace_word)
print("Updated Paragraph:", new_paragraph)

# Check starting word
start_word = input("Enter starting word to check: ")
print("Starts with given word:", paragraph.startswith(start_word))

# Check ending word
end_word = input("Enter ending word to check: ")
print("Ends with given word:", paragraph.endswith(end_word))
