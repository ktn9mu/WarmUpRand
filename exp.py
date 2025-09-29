import numpy as np
import matplotlib.pyplot as plt

def lcg(seed, a, c, m, size):
    numbers = []
    x = seed
    for _ in range(size):
        x = (a * x + c) % m
        numbers.append(x)
    return np.array(numbers) / m  # scale to [0, 1]

def exponential_rvs(lam, uniform_numbers):
    return -np.log(1 - uniform_numbers) / lam

if __name__ == "__main__":
    lam = 10
    size = 1000

    # Parameters for LCG
    seed = 12345
    a = 1664525
    c = 1013904223
    m = 2**32

    # Generate uniform numbers with LCG
    uniform_numbers = lcg(seed, a, c, m, size)

    # Generate exponential random variables
    data = exponential_rvs(lam, uniform_numbers)

    mean_val = np.mean(data)
    std_val = np.std(data)

    print(f"Mean: {mean_val:.6f}")
    print(f"Standard Deviation: {std_val:.6f}")

    # Plot histogram
    plt.hist(data, bins=30, density=True, alpha=0.7, color="skyblue")
    plt.title(f"Histogram of Exponential Distribution (λ={lam})")
    plt.xlabel("Value")
    plt.ylabel("Probability Density")
    plt.show()


