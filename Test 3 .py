c = {"Lily": 78, "James": 41, "Emma": 92, "Oliver": 76, "Sophia": 88}
print("Welcome to the Student Grade Checker!")
for a, b in c.items():
    print(f"Name: {a}, Grade: {b}")
print("The Average grade of the students is:", sum(c.values()) / 5)
print("The highest grade is:", max(c.values()))
print("The lowest grade is:", min(c.values()))
d = input("Enter the name of your child and I will give their exact grade!:")
if d in c:
    print("The grade of", d, "is:", c.get(d))
else:
   print("Sorry, your child doesnt go to this school.")