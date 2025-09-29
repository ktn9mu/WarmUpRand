# lpr.py
import numpy as np

def lcg(seed, a, c, m, size):
    numbers = []
    x = seed
    for _ in range(size):
        x = (a * x + c) % m
        numbers.append(x)
    return np.array(numbers)

def moments(data, order=4):
    mom = []
    for n in range(1, order+1):
        mom.append(np.mean(data**n))
    return mom

if __name__ == "__main__":
    seed = 12345
    a = 1664525
    c = 1013904223
    m = 2**32
    size = 1000000

    nums = lcg(seed, a, c, m, size)

    # Step 2 — scale to [0, 1]
    nums_scaled = nums / m

    # Calculate mean and std deviation
    mean_val = np.mean(nums_scaled)
    std_val = np.std(nums_scaled)

    print(f"Mean: {mean_val:.6f}")
    print(f"Standard Deviation: {std_val:.6f}")

    # Step 3 — calculate moments
    mom = moments(nums_scaled, 4)

    # Expected moments for uniform [0,1]:
    expected_moments = [0.5, 1/3, 0.25, 0.2]

    print("\nMoments of Generated Numbers:")
    for i in range(4):
        print(f"{i+1}th moment: {mom[i]:.6f} (expected: {expected_moments[i]:.6f})")

