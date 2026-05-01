import hashlib
from itertools import permutations


# Android gesture grid (3x3):
# [0][1][2]
# [3][4][5]
# [6][7][8]

SKIP_OVER = {
    (0, 2): 1, (2, 0): 1,
    (3, 5): 4, (5, 3): 4,
    (6, 8): 7, (8, 6): 7,
    (0, 6): 3, (6, 0): 3,
    (1, 7): 4, (7, 1): 4,
    (2, 8): 5, (8, 2): 5,
    (0, 8): 4, (8, 0): 4,
    (2, 6): 4, (6, 2): 4,
}


def get_all_valid_patterns():
    """Generate all valid Android gesture patterns (length 4-9, nodes 0-8)."""
    valid_patterns = []

    for length in range(4, 10):
        for pattern in permutations(range(9), length):
            valid = True
            used = set()
            for i in range(len(pattern)):
                if i > 0:
                    a, b = pattern[i - 1], pattern[i]
                    mid = SKIP_OVER.get((a, b))
                    if mid is not None and mid not in used:
                        valid = False
                        break
                used.add(pattern[i])
            if valid:
                valid_patterns.append(pattern)

    return valid_patterns


def pattern_to_hash(pattern):
    """Compute the SHA-1 hash of a gesture pattern."""
    return hashlib.sha1(bytes(pattern)).digest()


def crack_gesture_key(filepath):
    """Attempt to crack a gesture.key file by brute-forcing all valid patterns."""
    try:
        with open(filepath, "rb") as f:
            target_hash = f.read()
    except FileNotFoundError:
        print(f"Error: file '{filepath}' not found.")
        return None
    except IOError as e:
        print(f"Error reading file: {e}")
        return None

    print(f"Target hash : {target_hash.hex()}\n")

    print("Generating and testing all valid patterns...")
    patterns = get_all_valid_patterns()
    print(f"Total patterns to test: {len(patterns)}")

    for pattern in patterns:
        if pattern_to_hash(pattern) == target_hash:
            print(f"\n ==> Pattern found: {list(pattern)}")
            return pattern

    print("\n ==> No matching pattern found.")
    return None


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python crack.py <path_to/gesture.key>")
        sys.exit(1)

    crack_gesture_key(sys.argv[1])