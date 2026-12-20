
def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n

def meow(n):
    for _ in range(n):
        print("meow")

main()


# """ i = 0
# while i < 3:
#     print("meow")
#     i += 1 """

# """ for i in [0,1,2]: #using for loop to print meow 3 times
#     print("meow")

# for i in range(3): #using range function for maximum output we want
#     print("meow")


# print("meow\n" * 3, end="")  """#if you want to print the same thing without using loops


# """ while True:
#     n = int(input("What's n?"))
#     if n > 0:
#         break

# for _ in range(n):
#     print("meow") """
