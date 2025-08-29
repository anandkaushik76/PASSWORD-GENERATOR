import random

upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lower="abcdefghijklmnopqrstuvwxyz"
num="1234567890"
sym="!@#$%^&*()_~-+"
print("------The task starts form here------")
length=int(input("Enter the length of the password"))

password=upper+lower+num+sym

generated_password="".join(random.sample(password, length))

print(generated_password)
4