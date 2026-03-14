"""
file:factor_me.py
name : zeel patel
section : 44
email : zeelp1@umbc.edu
description: For this program you will factor a number into its prime factors less than 50.  If the number has factors greater than 50, then we'll just leave them unfactored.
date: 10/8/23
"""
if __name__ == "__main__":
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    factors = []

    n = int(input("Enter a number to factor: "))
    for prime in primes:
        while n % prime == 0:
            factors.append(prime)
            n //= prime

    remainder = n

    if factors:
        factors_str = "*".join([str(factor) for factor in factors])
        print("The factors are:", factors_str)
    else:
        print("We didn't find any factors")

    if remainder > 1:
        print(f"This part of the number couldn't be factored with primes less than 50:  {remainder}")
