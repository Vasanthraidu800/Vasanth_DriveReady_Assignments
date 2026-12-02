# Restructured version of SET01 set01_p01.py

# 1. Imports
# No imports are required.

# 2. Constants
RUNS = [6, 12, 4, 0, 15, 8, 3, 20]

# 3. Functions

def analyse_runs(runs):
    total_runs = sum(runs)
    highest = max(runs)
    lowest = min(runs)
    average = total_runs / len(runs)
    maiden = runs.count(0)
    bytes_used = len(runs) * 4

    print("Total runs      :", total_runs)
    print("Highest over    :", highest)
    print("Lowest over     :", lowest)
    print("Average per over:", average)
    print("Maiden overs    :", maiden)
    print("Bytes used      :", bytes_used)

# 4. Main function

def main():
    analyse_runs(RUNS)

# 5. Main guard
if __name__ == "__main__":
    main()

# main() keeps execution organized and makes the program easier to test or reuse.
# It also keeps the main guard small and makes the program's entry point clear.
