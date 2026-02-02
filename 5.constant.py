from typing import Final
# - Final is a type hint introduced in Python 3.8.
# - It indicates that a variable is intended to be a constant and should not be reassigned.
# - It’s a way of marking constants in Python, since Python doesn’t have a built-in const keyword.

PI: Final = 3.14159
GRAVITY: Final = 9.8
# - Here, PI and GRAVITY are declared as constants.
# - Type checkers will warn if there’s an attempt to reassign these variables.
# Type checkers will treat them as immutable values.




PI = 4  # ❌ Type checker will warn: Cannot assign to final name "PI" ,Attempting Reassignment
print(PI)  # This will print 3.14159, but the assignment above is incorrect

# - Final is only for static analysis, not runtime enforcement.- It helps you (and your team) avoid accidental changes to constants.

