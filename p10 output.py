Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
============= RESTART: C:/Users/BMSCECSE/Desktop/1WN24CS175/p10.py =============

Test Case 1
Input: P(x) -> Q(x)
CNF: (~P(x) | Q(x))

Test Case 2
Input: ~(P(x) & Q(x))
CNF: ~P(x) | ~Q(x)

Test Case 3
Input: ∀x ∃y Loves(x, y)
CNF: EXISTS f(x) Loves(x, f(x))

Test Case 4
Input: ∀x (P(x) -> ∃y (Q(y) & R(x, y)))
CNF: (P(x) -> EXISTS f(x) (Q(f(x)) & R(x, f(x))))

Test Case 5
Input: P(x) <-> Q(x)
CNF: ((~P(x) | Q(x)) & (~Q(x) | P(x)))
