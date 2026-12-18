

""" # ask user for their name
name = input("What's your name? ").strip().title()

# Remove whitespace from str and Capitalize user's name
# name = name.strip().title()

# Split user's name into first name and last name
first, last = name.split(" ")

#Say hello to user
print(f"Hello, {first}")
 """
def hello(to="world"):
  print("hello,", to)

hello()
name = input("what's your name? ")
hello(name)

