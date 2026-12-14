#Write a function to find squares of individual elements in a list using lambda function.

def findSquares(numbers):
    squaresOfNumbers = map(lambda x : x * x, numbers)
    return list(squaresOfNumbers)


numbers = input("Enter numbers separated by spaces: ").split()
numbers = map(int, numbers)
print("Squares of numbers: ", findSquares(numbers))