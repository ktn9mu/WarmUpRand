# lpr.py
import numpy as np

def lcg(seed, a, c, m, size):
    numbers = []
    x = seed
    for _ in range(size):
        x = (a * x + c) % m
        numbers.append(x)
    return np.array(numbers)

if __name__ == "__main__":
    seed = 12345      # Initial seed
    a = 1664525       # Multiplier (common value for LCG)
    c = 1013904223    # Increment
    m = 2**32         # Modulus
    size = 1000000    # Number of random numbers

    nums = lcg(seed, a, c, m, size)

    mean_val = np.mean(nums)
    std_val = np.std(nums)

    print(f"Mean: {mean_val}")
    print(f"Standard Deviation: {std_val}")

