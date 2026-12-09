import time
import matplotlib.pyplot as plt
from block1 import count_fastpow

def sensitivity_from_counts(n1, n2, p, p2):
    a, b, c = p
    ap, bp, cp = p2

    dp = max(
        abs(ap - a) / max(abs(a), 1),
        abs(bp - b) / max(abs(b), 1),
        abs(cp - c) / max(abs(c), 1)
    )

    if dp == 0:
        return 0

    return abs(n2 - n1) / max(n1, 1) / dp


def sensitivity(a, b, c, ap, bp, cp):
    n1 = count_fastpow(a, b, c)
    n2 = count_fastpow(ap, bp, cp)

    return sensitivity_from_counts(
        n1, n2, (a, b, c), (ap, bp, cp)
    )


def perturbations(a, b, c):
    result = [
        ((a - 1) % b, b, c),
        ((a + 1) % b, b, c),
        (a, b, (c - 1) % b),
        (a, b, (c + 1) % b)
    ]

    if b - 1 >= 2:
        result.append((
            a % (b - 1),
            b - 1,
            c % (b - 1)
        ))

    result.append((
        a % (b + 1),
        b + 1,
        c % (b + 1)
    ))

    return result


def kappa(a, b, c):
    n = count_fastpow(a, b, c)
    result = []

    for ap, bp, cp in perturbations(a, b, c):
        n2 = count_fastpow(ap, bp, cp)

        s = sensitivity_from_counts(
            n, n2,
            (a, b, c),
            (ap, bp, cp)
        )

        result.append(s)

    return max(result, default=0)


print("Изменение c на 1")

for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        if a >= b:
            continue

        for c in range(b):
            n1 = count_fastpow(a, b, c)
            n2 = count_fastpow(a, b, (c + 1) % b)

            print(a, b, c, n1, n2)


print("\nИзменение a на ±1")

for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        if a >= b:
            continue

        for c in range(b):
            n = count_fastpow(a, b, c)
            n_minus = count_fastpow((a - 1) % b, b, c)
            n_plus = count_fastpow((a + 1) % b, b, c)

            print(a, b, c, n, n_minus, n_plus)


print("\nИзменение b на ±1")

for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        if a >= b:
            continue

        for c in range(b):
            n = count_fastpow(a, b, c)

            n_minus = count_fastpow(
                a % (b - 1),
                b - 1,
                c % (b - 1)
            )

            n_plus = count_fastpow(
                a % (b + 1),
                b + 1,
                c % (b + 1)
            )

            print(a, b, c, n, n_minus, n_plus)


print("\nЧисло обусловленности для 10 точек")

points = [
    (2, 7, 4),
    (2, 7, 3),
    (3, 11, 1),
    (0, 7, 0),
    (0, 7, 1),
    (5, 13, 6),
    (2, 17, 0),
    (3, 17, 10),
    (5, 11, 7),
    (1, 7, 0)
]

for a, b, c in points:
    n = count_fastpow(a, b, c)
    print(a, b, c, n, kappa(a, b, c))


print("\nПримеры перехода от N = 0 к N > 0")

examples = [
    ((1, 2, 0), (0, 2, 0)),
    ((0, 3, 2), (2, 3, 2)),
    ((1, 3, 0), (0, 3, 0))
]

for p, p2 in examples:
    a, b, c = p
    ap, bp, cp = p2

    n1 = count_fastpow(a, b, c)
    n2 = count_fastpow(ap, bp, cp)

    s = sensitivity(a, b, c, ap, bp, cp)

    print("p =", p)
    print("p' =", p2)
    print("N(p) =", n1)
    print("N(p') =", n2)
    print("Строгая относительная чувствительность = бесконечность")
    print("Регуляризованная чувствительность =", s)
    print()