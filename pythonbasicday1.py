strng = input("Enter five numbers: ")
print(strng, type(strng))
stringlist = strng.split()
print(stringlist)
a, b,c,d,e = map(int, stringlist)
print(a + b+ c + d + e)
print("---------------------------------")
a = 100
b = 10.5
c = "Python"
d = True
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print("---------------------------------")
age = 21
print(isinstance(age, int))
#isinstance() function is used to check if an object is an instance of a particular class or a subclass thereof. It returns True if the object is an instance of the specified class or a subclass, and False otherwise.
print("---------------------------------")
result = None
print(result)
print(type(result))
print("---------------------------------")
age = "21"
new_age = int(age)
print(new_age)
print(type(new_age))
print("---------------------------------")
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Python"))
#Generally, zero and empty collections/strings are falsy; non-empty values and non-zero numbers are truthy.
print("---------------------------------")
name = input("Enter your name: ")
print("Welcome", name)
print("---------------------------------")
age = int(input("Enter your age: "))
print(age + 5)
print("---------------------------------")
a, b = input("Enter two numbers: ").split()
print(a)
print(b)
print("---------------------------------")
a, b, c = input("Enter three numbers: ").split()
print(a)
print(b)
print(c)
print("---------------------------------")
name = "Purva"
age = 21
print(name, age)
print("---------------------------------")
print("Python", "Java", "C++", sep=" | ")
print("---------------------------------")
print("Hello", end=" ")
print("Purva")
#not on new line as default instead of it prints on the same line as the previous print statement.
print("---------------------------------")
name = "Purva"
age = 21
print(f"My name is {name} and I am {age} years old.")
#insert var into string using f-string
print("---------------------------------")
print(10 / 3)
print(10 // 3)
#/ returns normal division. // performs floor division(return divisor)
print("---------------------------------")
a = 10
b = 20
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
# = means assignment
# == means comparison
print("---------------------------------")
"""
and	True when both conditions are true
or	True when at least one condition is true
not	Reverses the Boolean result
"""
age = 21
print(age >= 18 and age <= 30)
print(age < 18 or age > 60)
print(not age >= 18)
print("---------------------------------")
a = 10
a += 5#a=a+5
print(a)  # 15
a -= 3
print(a)  # 12
a *= 2
print(a)  # 24
a //= 4
print(a)  # 6
#value of a is updated after each operation
print("---------------------------------")
name = "Python"
print("P" in name)
print("z" not in name)
print("---------------------------------")
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print(a == c)#checks if values are same
print(a is c)#checks if both variables point to the same object in memory
print(a is b)
print("---------------------------------")
a = 5
b = 3
print(a & b)
print(a | b)
print(a ^ b)
print(a << 1)
print(a >> 1)




