'''
import math 
print(math.ceil(2.9))
print(10/3)
print(10//3)
print(10%3)
print(10 ** 3)
x=10
x+=3
print(x)
x=2.9
print(round(x))
print(abs(-2.9))
parenthesis
expone
mult or div
add or sub 
course = '''
'''
courses= 'python for beginners'
course = '''
'''
courses= 'python for beginners'
print(len(courses))
print(courses.upper())
print(courses.find('p'))
print(courses.replace('beginners','Absolute Beginners'))
print('python' in courses)
another=course[:]
print(courses[:])
first = 'john'
last ='smith'
msg= f'{first} [{last}] is a coder'
print(msg)
price = 10
rating = 4.9
name = 'dishank'
is_published= False
print(price)
full_name = 'john smith'
age = 20
is_new = True
name=input("what is your name ?") 
print(' Hi ' + name)
birth_year = int(input('Birth year:'))
print(type(birth_year))
age = 2019 - birth_year
print(age)
'''

name = input("What is your name? ")

print("Hello " + name)

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible")
else:
    print("You are not eligible")

players = ["Virat", "Rohit", "Gill"]

for player in players:
    print(player)

numbers = [10, 20, 30, 40]

total = 0

for number in numbers:
    total += number

print(total)

student = {
    "name": "Rahul",
    "marks": 92,
    "city": "Mumbai"
}

print(student["name"])
print(student["marks"])
print(student['city'])

def square(num):
    return num * num

print(square(5))