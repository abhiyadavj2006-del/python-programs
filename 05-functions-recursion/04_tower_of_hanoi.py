# Tower of Hanoi — Recursion
# Solves the Tower of Hanoi puzzle for 3 disks, printing each move.

def tower_of_hanoi(n, source, helper, target):
    """Move n disks from source peg to target peg using helper peg."""
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n - 1, source, target, helper)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, helper, source, target)

# change this value to try your own input (3 disks = 7 moves)
disks = 3

print(f"Tower of Hanoi with {disks} disks:")
tower_of_hanoi(disks, "A", "B", "C")
print(f"Total moves: {2 ** disks - 1}")

# Sample run:
# $ python3 04_tower_of_hanoi.py
# Tower of Hanoi with 3 disks:
# Move disk 1 from A to C
# Move disk 2 from A to B
# Move disk 1 from C to B
# Move disk 3 from A to C
# Move disk 1 from B to A
# Move disk 2 from B to C
# Move disk 1 from A to C
# Total moves: 7
