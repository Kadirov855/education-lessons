def greet():
    print("Hello!")

greet()   # funksiyani chaqirish
greet()   # uni xohlagancha qayta-qayta chaqirish mumkin

def greet(name):
    print(f"Hello, {name}!")

greet("Alex")
greet("Maria")

def introduce(name, age):
    print(f"{name} is {age} years old")

introduce("Alex", 13)

