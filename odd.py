#Write Python code to find the sum of all odd numbers from 1 to 30.
total=0
for i in range(1,31):
    if i%2!=0:
        total+=i
print(total)