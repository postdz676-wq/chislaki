import time
import matplotlib.pyplot as plt
from block1 import count_fastpow
from block2 import sensitivity_from_counts, perturbations

zero = 0
multiple = 0

max_k = -1
max_point = None
stable = None

values = []

graph_b = []
graph_fraction = []


for b in range(2, 51):
    changed_points = 0

    for a in range(b):
        for c in range(b):
            n = count_fastpow(a, b, c)
            values.append(n)

            if n == 0:
                zero += 1

            if n >= 2:
                multiple += 1

            neighbors = perturbations(a, b, c)

            k_values = []
            changed = False

            for ap, bp, cp in neighbors:
                n2 = count_fastpow(ap, bp, cp)

                if n2 != n:
                    changed = True

                s = sensitivity_from_counts(
                    n, n2,
                    (a, b, c),
                    (ap, bp, cp)
                )

                k_values.append(s)

            current_k = max(k_values, default=0)

            if current_k > max_k:
                max_k = current_k
                max_point = (a, b, c)

            if not changed:
                if stable is None:
                    stable = (a, b, c)

            else:
                changed_points += 1

    graph_b.append(b)
    graph_fraction.append(changed_points / (b * b))


print("Количество точек N = 0:", zero)
print("Количество точек N >= 2:", multiple)
print("Максимальная kappa:", max_k)
print("Точка максимума:", max_point)
print("Устойчивая точка:", stable)

if stable is not None:
    a, b, c = stable
    print("N устойчивой точки:", count_fastpow(a, b, c))


plt.hist(values, bins=20)
plt.xlabel("Количество решений N")
plt.ylabel("Количество точек")
plt.title("Распределение количества решений")
plt.grid()
plt.show()


plt.plot(graph_b, graph_fraction, 'o-')
plt.xlabel("b")
plt.ylabel("Доля точек с изменением N")
plt.title("Чувствительность модели при разных b")
plt.grid()
plt.show()