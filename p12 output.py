Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

============= RESTART: C:\Users\BMSCECSE\Desktop\1WN24CS175\p12.py =============

========== TEST CASE 1 ==========

Game Tree:
MAX
    ├── 3
    └── 5

Optimal Value: 5

========== TEST CASE 2 ==========

Game Tree:
MIN
    ├── 4
    └── 2

Optimal Value: 2

========== TEST CASE 3 ==========

Game Tree:
MAX
    ├── MIN
    │   ├── 3
    │   └── 5
    └── MIN
        ├── 2
        └── 9

Optimal Value: 3

========== TEST CASE 4 ==========

Game Tree:
MAX
    ├── MIN
    │   ├── 5
    │   └── 6
    └── MIN
        ├── 3
        └── 9

Optimal Value: 5

========== TEST CASE 5 ==========

Game Tree:
MAX
    ├── MIN
    │   ├── MAX
    │   │   ├── 3
    │   │   └── 5
    │   └── MAX
    │       ├── 6
    │       └── 9
    └── MIN
        ├── MAX
        │   ├── 1
        │   └── 2
        └── MAX
            ├── 7
            └── 8

Optimal Value: 5
