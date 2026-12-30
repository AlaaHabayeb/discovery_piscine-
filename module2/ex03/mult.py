#!/usr/bin/env python3

print("Enter the first number:")
first_number = float(input())

print("Enter the second number:")
second_number = float(input())

result = first_number * second_number

print(f"{first_number:g} x {second_number:g} = {result:g}")

if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
