"""Wyświetla prostą choinkę w konsoli."""


def main():
    wysokosc = 8

    for poziom in range(wysokosc):
        spacje = " " * (wysokosc - poziom - 1)
        galezie = "*" * (2 * poziom + 1)
        print(spacje + galezie)

    print(" " * (wysokosc - 1) + "|")


if __name__ == "__main__":
    main()
