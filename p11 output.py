Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
============= RESTART: C:/Users/BMSCECSE/Desktop/1WN24CS175/p11.py =============

Test Case 1
Facts: ['Human(Socrates)']
Query: Mortal(Socrates)
PROVED
Derived Facts:
Mortal(Socrates)

Test Case 2
Facts: ['Parent(John, Mary)']
Query: Ancestor(John, Mary)
PROVED
Derived Facts:
Ancestor(John, Mary)

Test Case 3
Facts: ['Parent(John, Mary)', 'Parent(Mary, Alice)']
Query: Ancestor(John, Alice)
PROVED
Derived Facts:
Ancestor(John, Mary)
Ancestor(Mary, Alice)
Ancestor(John, Alice)

Test Case 4
Facts: ['Student(Ravi)', 'Enrolled(Ravi)']
Query: Student(Ravi)
PROVED
Reason: Query already exists in the knowledge base.

Test Case 5
Facts: ['Human(Plato)']
Query: Doctor(Plato)
NOT PROVED
Reason: Query cannot be derived.
