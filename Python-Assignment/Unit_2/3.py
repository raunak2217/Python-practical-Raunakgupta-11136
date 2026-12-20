
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""
history = []
def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b                      
    if op == "pow": return math.pow(a, b)          
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)             
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")
def main():
    binary = {"+", "-", "*", "/", "pow"}
    unary = {"sqrt", "log", "sin", "cos", "tan"}
    print("Operations: + - * / pow sqrt log sin cos tan  | 'history' | 'quit'  (angles in degrees)")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op == "history":
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h}")
            continue
        status = "OK"
        try:
            if op not in binary | unary:
                raise ValueError("Unknown operation")
            a = float(input("First number : "))
            b = float(input("Second number: ")) if op in binary else None
            result = calculate(op, a, b)
        except ValueError as e:
            status = "ValueError"
            print("  Value error:", e)
        except ZeroDivisionError:
            status = "ZeroDivisionError"
            print("  Cannot divide by zero.")
        except OverflowError:
            status = "OverflowError"
            print("  Result too large.")
        except NegativeSqrtError as e:
            status = "NegativeSqrtError"
            print("  Custom error:", e)
        else:
            print("  Result =", result)
            history.append({"op": op, "a": a, "b": b, "result": result})
        finally:
            print(f"  [AUDIT] status={status}, valid calculations so far={len(history)}")
if __name__ == "__main__":
    main()
