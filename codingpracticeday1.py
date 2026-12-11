#1. Accept your name and print a welcome message using an f-string.
#2. Accept three numbers and calculate their average.
#3. Convert a temperature from Celsius to Fahrenheit.
#4. Accept two numbers and print their sum, difference, product and quotient.
#5. Swap two numbers without using a third variable.
#6. Calculate the total and percentage of five subject marks.
#7. Accept a number and print its square and cube.
#8. Accept a user's birth year and calculate their approximate age.

#Calculate simple interest
p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time: "))
si = (p * r * t) / 100
print("Simple Interest:", si)

#Calculate area of a circle
radius= float(input("radius of circle is :"))
pi= 3.14
area= pi*radius**2
print(f"area of circle is {area:.2f}")
#.2f displays the answer with two decimal places.

#swap 2 num
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
a,b=b,a
print("a =", a)
print("b =", b)

#Add two numbers
a=int(input("enter number 1: "))
b= int(input("enter number 2: "))
sum=a+b
print("add of a and b is" , sum)

#Write a program that accepts your name, age and college name and prints an introduction.
name, age, college_name=input("enter your name,age,college name: ").split()
age=int(age)
print(f"My name is {name}")
print(f"my age is {age}")
print(f"my college name is {college_name}")

#1. What is Python?	A high-level, general-purpose programming language.
#2. Who developed Python?	Guido van Rossum.
#3. Is Python case-sensitive?	Yes.
#4. What is a variable?	A name referring to an object/value.
#5. What is dynamic typing?	Variable types don't need explicit declaration.
#6. What is indentation?	Spaces used to define code blocks.
#7. What does type() do?	Returns the type of an object.
#8. What is type conversion?	Changing a value from one data type to another.
#9. Difference between / and //?	Normal division vs floor division.
#10. Difference between == and is?	Value equality vs object identity.
#11. What does input() return?	A string.
#12. What is None?	Represents the absence of a value.
#13. What is an f-string?	A string formatting method using expressions inside {}.
#14. What is a comment?	A non-executable note in code.
#15. What is PVM?	Python Virtual Machine, which executes Python bytecode.