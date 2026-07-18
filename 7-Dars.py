mevalar = ["olma", "banan", "gilos"]
sonlar = [10, 20, 30]
aralash = ["matn", 5, True]   # ro'yxatda har xil turdagi ma'lumotlar aralash kelishi mumkin

fruits = ["apple", "banana", "cherry"]
print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[-1])  # cherry (negative index counts from the end)


numbers = [10, 20, 30, 40, 50]
print(numbers[1:3])   # [20, 30]
print(numbers[:2])    # [10, 20]  (from start)
print(numbers[2:])    # [30, 40, 50]  (to end)

fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"
print(fruits)   # ["apple", "blueberry", "cherry"]
