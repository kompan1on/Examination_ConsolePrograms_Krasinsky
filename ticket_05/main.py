import argparse
# parser.add_argument("--values", type=int, nargs="+", required=True)
# parser.add_argument("--queries", type=int, nargs="+", required=True)
# parser.add_argument("--insert", action="store_true")


def print_list(values):
    if values:
        print(*values)
    else:
        print("EMPTY")
def build_parser():
    parser=argparse.ArgumentParser()
    parser.add_argument("--values", type=int, nargs="+", required=True)
    parser.add_argument("--queries", type=int, nargs="+", required=True)
    parser.add_argument("--insert", action="store_true")
    return parser

def q_sorting(values, q):
    indices = []
    for query in q:
        left = 0
        right = len(values)
        while left < right:
            mid = (left + right) // 2
            # Равные числа должны остаться слева от места вставки.
            if values[mid] <= query:
                left = mid + 1
            else:
                right = mid
        indices.append(left)
    return indices


def not_in_order(a, b, descending):
    """Проверяет, нужно ли поменять два элемента местами."""
    if descending:
        return a < b

    return a > b
def bubble(values, descending=False):
    """Сортировка пузырьком."""

    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if not_in_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

def main():
    p=build_parser()
    args = p.parse_args()
    result = q_sorting(args.values, args.queries)
    print_list(result)

if __name__=="__main__":
    main()