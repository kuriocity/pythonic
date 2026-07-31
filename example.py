nums = [1, 2, 3]
it = iter(nums)
print(next(it))  # 1
print(next(it))  # 2


# Generator example
# range(4) produces 0, 1, 2, 3.
def count_up(n):
    for i in range(n):
        yield i


gen = count_up(3)
print(next(gen))  # 0
print(next(gen))  # 1


with open("data.txt", "w") as f:
    f.write("Hello World")
# File is automatically closed here
