

def get_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Invalid input! Please enter a whole number.")
def prime_factors(n):
    factors, d = [], 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors
def is_prime(n):
    return n > 1 and prime_factors(n) == [n]
def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)
def is_palindrome(n):
    return str(n) == str(n)[::-1]
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a
def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))
def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice, try again.")
            continue                   
        if choice == "0":
            print("Goodbye!")
            break                        
        elif choice == "1":
            n = get_int("Enter a number (>1): ")
            if n < 2:
                print("  Number must be >= 2.")
            else:
                print(f"  Prime factors of {n}: {prime_factors(n)}")
                print(f"  Is prime? {'Yes' if is_prime(n) else 'No'}")
        elif choice == "2":
            n = get_int("Enter a non-negative number: ")
            if n < 0:
                print("  Number must be non-negative.")
            else:
                print(f"  Armstrong : {'Yes' if is_armstrong(n) else 'No'}")
                print(f"  Palindrome: {'Yes' if is_palindrome(n) else 'No'}")
        elif choice == "3":
            a, b = get_int("First number : "), get_int("Second number: ")
            if a <= 0 or b <= 0:
                print("  Both numbers must be positive.")
            else:
                g = gcd(a, b)
                print(f"  GCD = {g}, LCM = {a * b // g}")
        elif choice == "4":
            rows = get_int("Number of rows: ")
            if rows < 1:
                print("  Rows must be >= 1.")
            else:
                pyramid(rows)
        elif choice == "5":
            pass                         
            print("  Coming soon...")
if __name__ == "__main__":
    main()
