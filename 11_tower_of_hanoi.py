# Program 11: Solve the Tower of Hanoi problem for N disks using recursion

def tower_of_hanoi(n, source, auxiliary, destination):
    # base case: only 1 disk to move directly from source to destination
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    # recursive case 1: move top (n - 1) disks from source to auxiliary peg
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    # move the largest nth disk from source to destination peg
    print(f"Move disk {n} from {source} to {destination}")
    # recursive case 2: move (n - 1) disks from auxiliary to destination peg
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# test with 1 disk (boundary case) and 3 disks
print("Tower of Hanoi for 1 disk:")
tower_of_hanoi(1, "A", "B", "C")

print("\nTower of Hanoi for 3 disks:")
tower_of_hanoi(3, "A", "B", "C")
