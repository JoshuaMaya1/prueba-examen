def main():
    try:
        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))
        print(a + b)
    except ValueError:
        print("Error: ingrese valores numéricos válidos.")

if __name__ == "__main__":
    main()
