import numpy as np
import sys
import matplotlib
matplotlib.use('Qt5Agg') 
import matplotlib.pyplot as plt
from shared_functions import clean
def solve_quadratic_core(a,b,c):
    Δ = b**2 - (4*a*c)
    α = -b/(2*a)
    β = a*(α**2) + b*α + c
    solutions = []
        
    if Δ >= 0:
        x1 = (-b + Δ**0.5)/(2*a)
        x2 = (-b - Δ**0.5)/(2*a)
        if Δ > 0:
            solutions = [x1,x2]
        else:
            solutions = [x1]
    return {"a": a, "b": b, "c": c,"Δ": Δ,"α": α,"β": β,"solutions": solutions}
def show_graph(a, b, c, result):
    roots = result["solutions"]
    x = np.linspace(-10, 10, 400)
    y = a * x**2 + b * x + c
    x_vertex = -b / (2*a)
    xv = clean(x_vertex)
    y_vertex = result["β"]
    yv = clean(y_vertex)
    plt.style.use('default')
    plt.plot(x, y, label=f'{a}x² + {b}x + {c}')
    plt.title("Représentation graphique")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axhline(0, color='gray')
    plt.axvline(0, color='gray')
    plt.scatter(x_vertex, y_vertex, color='green')
    plt.annotate(f"Sommet ({xv}, {yv})", 
                (x_vertex, y_vertex), xytext=(-50, 40),
                textcoords="offset points", ha='center', color='green')
    if roots:
        if len(roots) == 2:
            x1, x2 = roots
            plt.scatter([x1, x2], [0, 0], color='red')
            plt.annotate(f"x₁ = {round(x1, 2)}", (x1, 0),
                         xytext=(-40, 10), textcoords="offset points",
                         ha='center', color='red')
            plt.annotate(f"x₂ = {round(x2, 2)}", (x2, 0),
                         xytext=(40, 10), textcoords="offset points",
                         ha='center', color='red')
        elif len(roots) == 1:
            x = roots[0]
            plt.scatter(x, 0, color='red')
            plt.annotate(f"x = {round(x, 2)}", (x, 0),
                         xytext=(0, 10), textcoords="offset points",
                         ha='center', color='red')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()

