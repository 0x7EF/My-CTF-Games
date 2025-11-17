import math

n = 5804720199182720948351502289021901470823615099680217960097150856375341527419530493
e = 65537
c = 3169787008784699451143956462654323511482213345661512773798868512000193310701871069
s = 153387847444645169728837969444467312810274  # leaked p + q

# Recover p and q
t = math.isqrt(s * s - 4 * n)
p = (s + t) // 2
q = (s - t) // 2

# Compute d
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

# Decrypt
m = pow(c, d, n)
flag = m.to_bytes((m.bit_length() + 7) // 8, "big").decode()

print(flag)

# The expected flag is: shellmates{T1ny_R54_1s_n3v3r_S4fe}

