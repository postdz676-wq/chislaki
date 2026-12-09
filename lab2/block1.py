import numpy as np


def fibonacci(n):
    F = [0, 1]
    for i in range(2, n + 1):
        F.append(F[-1] + F[-2])
    return F


def optimize(f, a, b, eps=1e-4, method="gold", budget=100000):
    cache = {}
    history = []
    points = []
    iterations = 0
    xb = None

    def ev(x):
        x = float(x)
        if x not in cache:
            if len(cache) >= budget:
                raise RuntimeError("budget")
            cache[x] = float(f(x))
            points.append((x, cache[x]))
        return cache[x]

    ev(a)
    ev(b)

    def can_eval(xs):
        new = len(set(float(x) for x in xs) - cache.keys())
        return len(cache) + new + 1 <= budget

    def finish(reason):
        xb = (a + b) / 2
        if xb not in cache and len(cache) < budget:
            ev(xb)
        return {
            "x": xb,
            "fx": cache.get(xb, np.nan),
            "a": a,
            "b": b,
            "L": b - a,
            "iterations": iterations,
            "Nf": len(cache),
            "reason": reason,
            "history": history,
            "points": points
        }

    if method == "grid":
        n = max(1, int(np.ceil((b-a)/eps)))
        if n > budget-2:
            return {
                "x": np.nan, "fx": np.nan,
                "a": a, "b": b, "L": b-a,
                "iterations": 0, "Nf": 2,
                "Nf_theory": n+1,
                "reason": "превышен лимит",
                "history": [], "points": points
            }

        xs = np.linspace(a, b, n+1)
        vals = [ev(x) for x in xs]
        j = int(np.argmin(vals))
        a = float(xs[max(0, j-1)])
        b = float(xs[min(n, j+1)])
        history.append((a, b, None, None))
        return finish("точность" if b-a <= 2*eps else "бюджет")

    delta = min(eps/2, (b-a)/4)

    if method == "dichotomy":
        q = (a+b)/2
        c, d = q-delta, q+delta

    elif method == "gold":
        t = (3-np.sqrt(5))/2
        c, d = a+t*(b-a), b-t*(b-a)

    elif method == "fib":
        F = fibonacci(100)
        m = 2
        while F[m] < (b-a)/(2*eps):
            m += 1
        c = a + F[m-2]/F[m]*(b-a)
        d = a + F[m-1]/F[m]*(b-a)

    elif method == "brent":
        x = w = v = (a+b)/2
        fx = fw = fv = ev(x)
        golden = 0.38196601125
        tol = eps

    else:
        raise ValueError("Неизвестный метод")

    if method != "brent":
        if not can_eval([c, d]):
            return finish("бюджет")
        fc, fd = ev(c), ev(d)

    while b-a > 2*eps:
        if method == "brent":
            if abs(x-(a+b)/2) <= 2*tol-(b-a)/2:
                break

            midpoint = (a+b)/2
            use_parabola = False

            if x != w and x != v and w != v:
                den = (x-w)*(fx-fv)-(x-v)*(fx-fw)
                if den != 0:
                    u = x - (
                        (x-w)**2*(fx-fv) -
                        (x-v)**2*(fx-fw)
                    )/(2*den)

                    if a+tol < u < b-tol and abs(u-x) < (b-a)/2:
                        use_parabola = True

            if use_parabola:
                step = u-x
                typ = "парабола"
            else:
                step = golden*(b-a)*(1 if x < midpoint else -1)
                u = x+step
                typ = "золотое сечение"

            if abs(u-x) < tol:
                u = x+np.sign(step if step != 0 else 1)*tol

            if not can_eval([u]):
                return finish("бюджет")

            fu = ev(u)

            if fu <= fx:
                if u < x:
                    b = x
                else:
                    a = x
                v, fv = w, fw
                w, fw = x, fx
                x, fx = u, fu
            else:
                if u < x:
                    a = u
                else:
                    b = u

                if fu <= fw or w == x:
                    v, fv = w, fw
                    w, fw = u, fu
                elif fu <= fv or v == x or v == w:
                    v, fv = u, fu

            history.append((a, b, u, typ))
            iterations += 1
            continue

        if fc <= fd:
            b = d
            d, fd = c, fc

            if method == "dichotomy":
                q = (a+b)/2
                c, d = q-delta, q+delta

            elif method == "gold":
                c = a+(3-np.sqrt(5))/2*(b-a)

            elif method == "fib":
                m -= 1
                if m >= 3:
                    c = a+F[m-2]/F[m]*(b-a)
                else:
                    c = (a+b)/3
                    d = 2*(a+b)/3

        else:
            a = c
            c, fc = d, fd

            if method == "dichotomy":
                q = (a+b)/2
                c, d = q-delta, q+delta

            elif method == "gold":
                d = b-(3-np.sqrt(5))/2*(b-a)

            elif method == "fib":
                m -= 1
                if m >= 3:
                    d = a+F[m-1]/F[m]*(b-a)
                else:
                    c = (a+b)/3
                    d = 2*(a+b)/3

        if not can_eval([c, d]):
            return finish("бюджет")

        fc, fd = ev(c), ev(d)
        history.append((a, b, c, d))
        iterations += 1

    reason = "точность" if b-a <= 2*eps else "округление"
    return finish(reason)


def reference(name, x, c=0.37, r=0.4):
    if name == "f1":
        return -2, abs(x+2)
    if name == "f2":
        return -2, abs(x-2)
    if name in ["f3", "f4", "f5"]:
        return 0, abs(x-c)
    if name == "f6":
        return 0, max(abs(x-c)-r, 0)


def result_row(name, method, eps, result, f):
    fstar, distance = reference(name, result["x"])
    return {
        "Функция": name,
        "Метод": method,
        "eps": eps,
        "Nf": result["Nf"],
        "L": result["L"],
        "xb": result["x"],
        "Ex": distance,
        "Ef": f(result["x"])-fstar,
        "Остановка": result["reason"]
    }
    
c = 0.37
r = 0.4

funcs = {
    "f1": lambda x: x,
    "f2": lambda x: -x,
    "f3": lambda x: (x-c)**2,
    "f4": lambda x: abs(x-c),
    "f5": lambda x: (x-c)**4,
    "f6": lambda x: max(abs(x-c)-r, 0)**2
}