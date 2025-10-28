def clean(x):
    if abs(x) < 1e-10:
        return "0"
    return str(int(x)) if x % 1 == 0 else str(round(x, 2))

