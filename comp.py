# 1. Python program that uses a list comprehension to generate a list of squares of numbers from 1 to 10
squares=[i**2 for i in range(1,11)]
print(squares)

#2. set of unique squares using set comprehension
squares={i**2 for i in range(1,11)}
print("set of unique squares :")
print(squares)

#  Dictionary by using dictionary comprehension where key are numbers and values with their squares
squares={n:n**2 for n in range(1,11)}
print(squares)