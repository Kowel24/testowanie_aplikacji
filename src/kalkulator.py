def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero!")
    return a / b

if __name__ == "__main__":
    print("Wynik mnożenia:", multiply(4, 5))
    print("Wynik dzielenia:", divide(10, 2))
