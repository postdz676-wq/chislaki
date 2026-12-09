import time
import matplotlib.pyplot as plt


def count_naive(a, b, c):
    count = 0
    a %= b
    c %= b

    for y in range(b):
        x = 1 % b
        for _ in range(y):
            x = x * a % b
        if x == c:
            count += 1

    return count


def count_fastpow(a, b, c):
    a %= b
    c %= b
    count = 0

    for y in range(b):
        if pow(a, y, b) == c:
            count += 1

    return count


def count_iter(a, b, c):
    a %= b
    c %= b
    count = 0
    x = 1 % b

    for y in range(b):
        if x == c:
            count += 1
        x = x * a % b

    return count


tests = [
    (2, 7, 4, 2),
    (2, 7, 3, 0),
    (3, 11, 1, 1),
    (0, 7, 0, 1),
    (0, 7, 1, 1)
]

print("Проверочная таблица")
print("a  b  c  naive  fastpow  iter")

for a, b, c, expected in tests:
    n1 = count_naive(a, b, c)
    n2 = count_fastpow(a, b, c)
    n3 = count_iter(a, b, c)

    print(a, b, c, n1, n2, n3)

    assert n1 == n2 == n3 == expected


bs = [100, 300, 1000, 3000, 10000]

times_naive = []
times_fast = []
times_iter = []

for b in bs:
    a, c = 2, 1

    t = time.perf_counter()
    count_naive(a, b, c)
    times_naive.append(time.perf_counter() - t)

    t = time.perf_counter()
    count_fastpow(a, b, c)
    times_fast.append(time.perf_counter() - t)

    t = time.perf_counter()
    count_iter(a, b, c)
    times_iter.append(time.perf_counter() - t)


print("\nВремя работы")
print("b       naive       fastpow       iter")

for i, b in enumerate(bs):
    print(b, times_naive[i], times_fast[i], times_iter[i])


print("\nВо сколько раз naive медленнее iter:")
print(times_naive[-1] / max(times_iter[-1], 1e-12))

print("\nОценка времени naive при b = 100000:")
print(times_naive[-1] * 100)


plt.loglog(bs, times_naive, 'o-', label='Naive')
plt.loglog(bs, times_fast, 'o-', label='Fastpow')
plt.loglog(bs, times_iter, 'o-', label='Iter')

plt.xlabel("b")
plt.ylabel("Время (сек)")
plt.title("Сравнение времени работы")
plt.legend()
plt.grid()
plt.show()