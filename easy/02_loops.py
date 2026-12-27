# ============================================================
# Problem: Loops (HackerRank - Python, Easy)
# ------------------------------------------------------------
# Theory:
# - A loop is a control structure that repeats a block of code.
#   Each repetition is called an iteration.
# - for loop: used when the number of iterations is known.
#   range(n) generates 0 to n-1. range(start, stop) excludes
#   the stop value. range(start, stop, step) uses a step.
# - while loop: repeats while its condition is True. If the
#   condition never changes, it becomes an infinite loop.
# - break exits the loop immediately. continue skips the
#   current iteration.
# - Indentation decides which lines belong inside the loop.
# Task: read n, print the square of every non-negative
# integer less than n, one per line.
# ============================================================

if __name__ == '__main__':
    n = int(input())
    for i in range(n):
        print(i * i)
