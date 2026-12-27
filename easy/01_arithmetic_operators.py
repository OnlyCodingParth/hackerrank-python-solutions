# ============================================================
# Problem: Arithmetic Operators (HackerRank - Python, Easy)
# ------------------------------------------------------------
# Theory:
# - input() reads one line from the user and returns a string.
# - int() converts that string into an integer.
# - Arithmetic operators: + addition, - subtraction,
#   * multiplication, / division, // floor division,
#   % modulus (remainder), ** power.
# - print() displays output, one call per line.
# - if __name__ == '__main__': is the main guard. The code
#   below it runs only when this file is executed directly.
# Task: read a and b, print a+b, a-b, a*b on separate lines.
# ============================================================

if __name__ == '__main__':
    a = int(input())
    b = int(input())
    print(a + b)
    print(a - b)
    print(a * b)
