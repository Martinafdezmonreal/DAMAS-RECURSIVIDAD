import time
import random

def is_valid(state, row, col):
    for c in range(col):
        if state[c] == row or abs(state[c] - row) == abs(c - col):
            return False
    return True

# Algoritmo recursivo (Backtracking)
def solve_n_queens_recursive(n):
    solutions = []

    def backtrack(state, col):
        if col == n:
            solutions.append(state[:])
            return
        for row in range(n):
            if is_valid(state, row, col):
                state[col] = row
                backtrack(state, col + 1)
                state[col] = -1

    backtrack([-1]*n, 0)
    return solutions

# Algoritmo iterativo (Backtracking con pila)
def solve_n_queens_iterative(n):
    solutions = []
    stack = [([-1]*n, 0)]
    while stack:
        state, col = stack.pop()
        if col == n:
            solutions.append(state[:])
            continue
        for row in range(n-1, -1, -1):  # Reverse for same order as recursive
            if is_valid(state, row, col):
                new_state = state[:]
                new_state[col] = row
                stack.append((new_state, col + 1))
    return solutions

# Ejecución y tabla de resultados
def print_results():
    print(f"{'n':>2} | {'Soluciones':>10} | {'Tiempo (s)':>10}")
    print("-"*30)
    for n in range(4, 9):
        start = time.time()
        sols = solve_n_queens_recursive(n)
        t = time.time() - start
        print(f"{n:>2} | {len(sols):>10} | {t:>10.5f}")

if __name__ == "__main__":
    print("Algoritmo Recursivo:")
    print_results()
    print("\nAlgoritmo Iterativo:")
    for n in range(4, 9):
        start = time.time()
        sols = solve_n_queens_iterative(n)
        t = time.time() - start
        print(f"n={n}, soluciones={len(sols)}, tiempo={t:.5f}s")