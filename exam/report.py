import math as m

def f(x):
    return x**2 - 2

def df(x):
    return 2 * x

def newton(x0, n, round_to=None):
    x = x0
    for k in range(1, n + 1):
        x = x - f(x)  /  df(x)
        if round_to is not None:
            x = round(x, round_to)
        e_abs = abs(x - m.sqrt(2))
        e_rel = e_abs / m.sqrt(2)
        print(f"k={k} x={x:.10f} E_abs={e_abs:.2e} E_rel={e_rel:.2e}")
    return x

print("\n x_0 = 1.5")
x15 = newton(1.5, 2)

print("\n x_0 = 0.1")
x01 = newton(0.1, 2)

print("\n сравнение корня с точным значением")
print("sqrt(2) =", m.sqrt(2))
print("x_0 = 1.5:", abs(x15 - m.sqrt(2)))
print("x_0 = 0.1:", abs(x01 - m.sqrt(2)))

print("\n округление до 4 знаков")
newton(1.5, 2, round_to=4)