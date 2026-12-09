import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from block1 import optimize, funcs, result_row


def task3():
    f = lambda x: (x-0.37)**2

    for method in ["dichotomy", "gold", "fib"]:
        res = optimize(f, -2, 2, 1e-6, method)
        lengths = [x[1]-x[0] for x in res["history"]]

        plt.figure()
        plt.plot(lengths)
        plt.title(method)
        plt.xlabel("Итерация")
        plt.ylabel("L")
        plt.grid()
        plt.show()

        ratios = np.array(lengths[1:])/np.array(lengths[:-1])

        plt.figure()
        plt.plot(ratios)
        plt.title(method + " ratios")
        plt.xlabel("Итерация")
        plt.ylabel("L(k+1)/L(k)")
        plt.grid()
        plt.show()


def task4():
    rows = []
    methods = ["grid", "dichotomy", "gold", "fib"]

    for name, f in funcs.items():
        for eps in [1e-2, 1e-4, 1e-6]:
            for method in methods:
                res = optimize(f, -2, 2, eps, method)
                rows.append(result_row(name, method, eps, res, f))

    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    df.to_csv("accuracy.csv", index=False)

    for name in funcs:
        part = df[df["Функция"] == name]
        plt.figure()

        for method in methods:
            p = part[part["Метод"] == method]
            plt.plot(p["eps"], p["Nf"], marker="o", label=method)

        plt.xscale("log")
        plt.yscale("log")
        plt.gca().invert_xaxis()
        plt.xlabel("eps")
        plt.ylabel("Nf")
        plt.title(name)
        plt.legend()
        plt.grid()
        plt.show()


def task4_budget():
    rows = []
    methods = ["grid", "dichotomy", "gold", "fib"]

    for name in ["f3", "f6"]:
        for budget in [10, 20, 40]:
            for method in methods:
                res = optimize(
                    funcs[name], -2, 2, 1e-10,
                    method, budget
                )
                rows.append(result_row(
                    name, method, budget, res, funcs[name]
                ))

    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    df.to_csv("budget.csv", index=False)


def task5():
    g = lambda x: min(
        (x-1.2)**2,
        (x+0.8)**2+0.15
    )

    for a, b in [(-2, 2), (0.5, 2)]:
        x = np.linspace(a, b, 1000)

        plt.figure()
        plt.plot(x, [g(t) for t in x])
        plt.title(f"g(x), [{a}, {b}]")
        plt.grid()
        plt.show()

        for method in ["grid", "dichotomy", "gold", "fib"]:
            res = optimize(g, a, b, 1e-4, method)
            print(method, res["x"], res["L"],
                  res["Nf"], res["reason"])

            if method != "grid":
                print(res["history"])


def task6():
    for name in ["f3", "f5"]:
        f = funcs[name]

        for A in [1e-12, 1, 1e12]:
            for B in [0, 1e16]:
                fe = lambda x, A=A, B=B: A*f(x)+B
                res = optimize(fe, -2, 2, 1e-6, "gold")

                print(name, A, B)
                print(res["x"], res["L"], res["Nf"])
                print("Исходная ошибка:", f(res["x"]))


def task7():
    rows = []

    for name in ["f3", "f4", "f5"]:
        f = funcs[name]

        for eps in [1e-4, 1e-6]:
            for method in ["gold", "brent"]:
                res = optimize(f, -2, 2, eps, method)
                rows.append(result_row(
                    name, method, eps, res, f
                ))

    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    df.to_csv("brent.csv", index=False)


if __name__ == "__main__":
    c, r = 0.37, 0.4

    funcs = {
        "f1": lambda x: x,
        "f2": lambda x: -x,
        "f3": lambda x: (x-c)**2,
        "f4": lambda x: abs(x-c),
        "f5": lambda x: (x-c)**4,
        "f6": lambda x: max(abs(x-c)-r, 0)**2
    }

    task3()
    task4()
    task4_budget()
    task5()
    task6()
    task7()
