import math

n = 10
p = 0.5

# Binomial PMF
def pmf(k):
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))

# Probability of getting 2, 3 or 4 heads
probability = pmf(2) + pmf(3) + pmf(4)

print("P(X = 2) =", pmf(2))
print("P(X = 3) =", pmf(3))
print("P(X = 4) =", pmf(4))
print("P(2 <= X <= 4) =", probability)