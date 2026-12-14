#Write a function to find the perimeter of a square.

def perimeterOfSquare(side):
    return 4 * side

side = int(input("Enter a side of square: "))
print("Perimeter = ", perimeterOfSquare(side))