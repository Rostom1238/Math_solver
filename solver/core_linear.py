from shared_functions import clean
def solve_linear_core(a, b):
    if a == 0:
        return None
    else :
        x = clean((-b / a))
        return {'x':x}
