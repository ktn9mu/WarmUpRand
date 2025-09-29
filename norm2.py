# norm2.py

import numpy as np
import matplotlib.pyplot as plt

def generate_correlated_normals(mean1, std1, mean2, std2, rho, n=10000):
    """
    Generate correlated normal random variables.
    """
    cov = rho * std1 * std2
    cov_matrix = [[std1**2, cov], [cov, std2**2]]
    mean = [mean1, mean2]
    data = np.random.multivariate_normal(mean, cov_matrix, size=n)
    return data

def plot_heatmaps(rhos):
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    axs = axs.flatten()

    for i, rho in enumerate(rhos):
        data = generate_correlated_normals(0, 1, 0, 2, rho, 10000)
        h = axs[i].hist2d(data[:,0], data[:,1], bins=50, cmap='viridis')
        axs[i].set_title(f"ρ = {rho}")
        axs[i].set_xlabel("X")
        axs[i].set_ylabel("Y")
        fig.colorbar(h[3], ax=axs[i])

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    rhos = [0.5, 0, 1, -1]
    plot_heatmaps(rhos)

