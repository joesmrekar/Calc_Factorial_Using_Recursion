
def factorial(n):
    #  Base condition
    if n == 0 or n == 1:
        return 1
    
    #  Recursive return
    return n * factorial(n - 1)


def main():
    
    number = int(input("Enter a number: "))
        
    result = factorial(number)
        
    print("The factorial of", number, "is:", result)


main()


