#using try and except function  for error handling
def main():
    x = get_int()
    print(f"x is {x}")



def get_int():
 while True:
    try:
        return int(input("What's x? "))
    except ValueError:
        print("x is not an integer") # or if we want to just repeat the question "What's x we can simply use pass function after it"
        # pass

main()


     