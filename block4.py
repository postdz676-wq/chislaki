import time
import matplotlib.pyplot as plt
from block2 import sensitivity_from_counts, perturbations

K = 500


def get_Y(b):
    return {
        (i * (b - 1)) // (K - 1)
        for i in range(K)
    }


def count_sp_naive(a, b, c):
    a %= b
    c %= b
    count = 0

    for y in get_Y(b):
        x = 1 % b

        for _ in range(y):
            x = x * a % b

        if x == c:
            count += 1

    return count


def count_sp_fastpow(a, b, c):
    a %= b
    c %= b

    return sum(
        pow(a, y, b) == c
        for y in get_Y(b)
    )


def count_sp_iter(a, b, c):
    a %= b
    c %= b

    Y = get_Y(b)
    count = 0
    x = 1 % b

    for y in range(b):
        if y in Y and x == c:
            count += 1

        x = x * a % b

    return count


print("Проверка совпадения разреженных алгоритмов")

for b in [1000, 10000, 100000]:
    for a, c in [(2, 1), (3, 2), (5, 1)]:
        n1 = count_sp_naive(a, b, c)
        n2 = count_sp_fastpow(a, b, c)
        n3 = count_sp_iter(a, b, c)

        print(b, a, c, n1, n2, n3)

        assert n1 == n2 == n3


print("\nЗамеры времени")

bs = [10**3, 10**5, 10**7, 10**9, 10**12, 10**15]

for b in bs:
    a, c = 2, 1

    t = time.perf_counter()
    result = count_sp_fastpow(a, b, c)
    fast_time = time.perf_counter() - t

    print("\nb =", b)
    print("Fastpow:", fast_time, "сек")
    print("Ответ:", result)

    if b <= 100000:
        t = time.perf_counter()
        result = count_sp_naive(a, b, c)
        naive_time = time.perf_counter() - t

        t = time.perf_counter()
        result = count_sp_iter(a, b, c)
        iter_time = time.perf_counter() - t

        print("Naive:", naive_time, "сек")
        print("Iter:", iter_time, "сек")

    else:
        print("Naive: не выполнять")
        print("Iter: не выполнять")


def sp_sensitivity(a, b, c, ap, bp, cp):
    n1 = count_sp_fastpow(a, b, c)
    n2 = count_sp_fastpow(ap, bp, cp)

    return sensitivity_from_counts(
        n1, n2,
        (a, b, c),
        (ap, bp, cp)
    )


def sp_kappa(a, b, c):
    result = []

    for ap, bp, cp in perturbations(a, b, c):
        result.append(
            sp_sensitivity(a, b, c, ap, bp, cp)
        )

    return max(result, default=0)


print("\nЧисло обусловленности разреженной модели")

for b in [10**6, 10**9, 10**12]:
    print("b =", b)
    print("kappa =", sp_kappa(2, b, 1))


print("\nПроверка Nsp при b = 10^12 и c = 1")

b = 10**12

for a in [0, 1, 2, 3, 5]:
    print("a =", a, "Nsp =", count_sp_fastpow(a, b, 1))