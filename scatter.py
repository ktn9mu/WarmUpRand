#!/usr/bin/env python
import numpy as np
import matplotlib.pyplot as plt

def main():
    # Generate 1000 pairs of uniform random numbers between 0 and 1
    n = 1000
    x = np.random.rand(n)
    y = np.random.rand(n)

    # Create scatter plot
    plt.figure(figsize=(6,6))
    plt.scatter(x, y, color='blue', s=10, marker='o', edgecolors='none')

    # Set limits to [0,1] like in the slide
    plt.xlim(0, 1)
    plt.ylim(0, 1)

    # Label axes
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Uniform Random Numbers")

    # Save to PDF
    plt.savefig("scatter.pdf")
    plt.show()

if __name__ == "__main__":
    main()

