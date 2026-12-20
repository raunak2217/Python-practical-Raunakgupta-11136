

operations_count = 0     
def track():
    global operations_count
    operations_count += 1
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])
def binary_search(lst, target, low=0, high=None):   
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}" 
    return local_msg
def pipeline(data, discount=10):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared
def read_list():
    return [float(x) if "." in x else int(x) for x in input("Enter numbers separated by spaces: ").split()]
def main():
    while True:
        print("\n1.Recursion toolkit  2.Arguments & scope  3.Data pipeline  0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = int(input("Enter n (<=25): "))
                track()
                print("Fibonacci series:", [fibonacci(i) for i in range(n)])
                print(f"{n}! =", factorial(n))
                lst = sorted(read_list())
                print("Recursive sum:", list_sum(lst))
                t = int(input("Search value (binary search): "))
                print("Index in sorted list:", binary_search(lst, t))
            elif ch == "2":
                print(greet("Asha"))
                print(greet("Ravi", greeting="Namaste"))
                print(greet(punctuation="?", name="Meera"))
                print("Total operations executed (global):", operations_count)
            elif ch == "3":
                data = read_list()
                c, e, d, s = pipeline(data)
                print("Cleaned (no negatives):", c)
                print("Even numbers          :", e)
                print("10% discounted values :", d)
                print("Squared values        :", s)
            elif ch == "0":
                print("Total operations executed:", operations_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("  Invalid input, please enter numbers only.")
if __name__ == "__main__":
    main()
