#  V = (1/3) * h * (S1 + S2 + (S1 * S2) ** 0.5)


def pyramid(h, S1, S2):
    V = (1/3) * h * (S1 + S2 + ((S1 * S2) ** 0.5))
    print(V)


def main():
    h = int(input('Введите высоту усеченной пирамиды: '))
    S1 = int(input('Введите площадь малого сечения: '))
    S2 = int(input('Введите площадь большего сечения: '))
    pyramid(h, S1, S2)


if __name__ == "__main__":                              
    main()
