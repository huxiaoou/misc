if __name__ == "__main__":
    import numpy as np
    import scipy.stats as sps

    size = 10000  # sample size
    p = 0.5
    q = 1 - p

    alpha = 0.05  # rise and fall amplitude, range in (0, 1)

    # (1 + alpha) ** k0 * (1 - alpha) ** (size - k0) > 1
    t = np.log(1 + alpha) / np.log(1 - alpha)
    k0 = 1 / (1 - t) * size  # minimium times to win in sample size

    # Xi = 1 <=> r_i = alpha  <=> 1 + r_i > 0
    # Xi = 0 <=> r_i = -alpha <=> 1 + r_i < 0
    # P(Xi=1) = p = 1 - P(Xi=0)
    # EXi = p, Var(Xi) = pq
    # Sn = X1 + X2 + ... + Xn
    # Sn ~ N(np, npq)

    z = (k0 - size * p) / np.sqrt(size * p * q)  # approximate of normalized k0
    prob = 1 - sps.norm.cdf(z)

    print(f"{size = :}")
    print(f"{k0   = :.2f}")
    print(f"{z    = :.4f}")
    print(f"{prob = :.4f}")
