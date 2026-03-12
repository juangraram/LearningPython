#!/usr/bin/python3

# Create a program that print every student from the list.

# We can iterate a list using a range function, but the syntax could be more complicated:



students = ["Alice", "Bob", "Charlie"]
for i in range(0, len(students)):
    print("Hello,", students[i])

# 

students = ["Alice", "Bob", "Charlie"]
for student in students:
    print(f'Hello, {student}')