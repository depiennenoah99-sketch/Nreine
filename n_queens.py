
import sys
from pysat.solvers import Solver
from pysat.card import CardEnc

def solve_n_queens(n):
    if n < 1:
        print("La taille doit être supérieure à 0.")
        return

    # Une variable représente la position d'une reine
    # dans une case (ligne, colonne).
    def var(row, col):
        return row * n + col + 1

    clauses = []

    # Une reine par ligne.
    for row in range(n):
        clauses.append([var(row, col) for col in range(n)])

        # Au plus une reine par ligne.
        for c1 in range(n):
            for c2 in range(c1 + 1, n):
                clauses.append([-var(row, c1), -var(row, c2)])

    # Une reine par colonne.
    for col in range(n):
        clauses.append([var(row, col) for row in range(n)])

        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                clauses.append([-var(r1, col), -var(r2, col)])

    # Pas deux reines sur une même diagonale.
    for r1 in range(n):
        for c1 in range(n):
            for r2 in range(r1 + 1, n):
                c2 = c1 + (r2 - r1)
                if c2 < n:
                    clauses.append([-var(r1, c1), -var(r2, c2)])

                c2 = c1 - (r2 - r1)
                if c2 >= 0:
                    clauses.append([-var(r1, c1), -var(r2, c2)])

    with Solver(name="g3", bootstrap_with=clauses) as solver:
        if not solver.solve():
            print(f"Aucune solution pour {n} reines.")
            return

        model = set(lit for lit in solver.get_model() if lit > 0)

    print(f"Solution pour {n} reines :")
    for row in range(n):
        print(" ".join(
            "Q" if var(row, col) in model else "."
            for col in range(n)
        ))

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    solve_n_queens(n)
