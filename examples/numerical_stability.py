
import math


def main():
    x = 1e16

    # Direct formula: suffers from cancellation
    direct = math.sqrt(x + 1) - math.sqrt(x)

    # Rationalized formula: numerically stable
    stable = 1 / (math.sqrt(x + 1) + math.sqrt(x))

    print("Direct result:", direct)
    print("Stable result:", stable)


if __name__ == "__main__":
    main()
