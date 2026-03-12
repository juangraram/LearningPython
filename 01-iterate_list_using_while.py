#!/usr/bin/python3

# Create a program that checks if a number into a list remainder is 0 using a while

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
index = 0

while index < len(numbers):
    if numbers[index] % 2 == 0:
        print(numbers[index])
    index += 1
