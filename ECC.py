# Elliptic Curve parameters: y^2 = x^3 + ax + b mod p
a = 2
b = 3
p = 97   # small prime

# ---------- Point Operations ----------

def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    # Point at infinity case
    if x1 == x2 and (y1 + y2) % p == 0:
        return None

    # Point doubling
    if P == Q:
        return point_double(P)

    # Slope
    m = ((y2 - y1) * pow(x2 - x1, -1, p)) % p

    x3 = (m*m - x1 - x2) % p
    y3 = (m*(x1 - x3) - y1) % p

    return (x3, y3)


def point_double(P):
    if P is None:
        return None

    x, y = P

    m = ((3*x*x + a) * pow(2*y, -1, p)) % p

    x3 = (m*m - 2*x) % p
    y3 = (m*(x - x3) - y) % p

    return (x3, y3)


# Scalar multiplication (k * P)
def scalar_mult(k, P):
    result = None
    temp = P

    while k > 0:
        if k % 2 == 1:
            result = point_add(result, temp)
        temp = point_double(temp)
        k = k // 2

    return result


# ---------- Key Generation ----------

G = (3, 6)      # Base point
d = 2           # Private key (small value)

Q = scalar_mult(d, G)   # Public key

print("Private Key:", d)
print("Public Key:", Q)


# ---------- Message (Small Value Test) ----------
message = 5   # small numeric message

# Convert message to point
M = scalar_mult(message, G)
print("Message Point:", M)


# ---------- Encryption ----------
k = 3   # random small number

C1 = scalar_mult(k, G)
C2 = point_add(M, scalar_mult(k, Q))

print("\nEncrypted:")
print("C1:", C1)
print("C2:", C2)


# ---------- Decryption ----------
def point_neg(P):
    if P is None:
        return None
    x, y = P
    return (x, (-y) % p)

dC1 = scalar_mult(d, C1)

M_decrypted = point_add(C2, point_neg(dC1))

print("\nDecrypted Message Point:", M_decrypted)