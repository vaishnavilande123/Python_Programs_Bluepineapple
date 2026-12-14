#Write a python function to identify non-prime numbers.
import math

def findNonPrimeNumbers(n):
    nonPrimeNumbers = []

    for num in range(2, n + 1):
        if isNotPrime(num):
            nonPrimeNumbers.append(num)
  
    return nonPrimeNumbers

def isNotPrime(num):
    i = 2

    while(i <= math.sqrt(num)):
        if num % i == 0:
            return False
        
        i += 1
    return True

n = int(input("Enter nth term: "))
print(findNonPrimeNumbers(n))






