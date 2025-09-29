#!/usr/bin/env python3
"""
entropy.py - Compute Shannon entropy of a file (text or binary).

Usage:
    python entropy.py <filename>
"""

import sys
import math
from collections import Counter

def shannon_entropy(data: bytes) -> float:
    """Compute Shannon entropy (in bits per byte)."""
    if not data:
        return 0.0
    length = len(data)
    counts = Counter(data)
    entropy = 0.0
    for count in counts.values():
        p = count / length
        entropy -= p * math.log2(p)
    return entropy / math.log2(256)

def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <filename>")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        with open(filename, "rb") as f:   # open in binary mode so works for any file
            data = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    entropy = shannon_entropy(data)
    size = len(data)

    print(f"File: {filename}")
    print(f"Size: {size} bytes")
    print(f"Shannon entropy: {entropy:.4f} bits per byte")

if __name__ == "__main__":
    main()

