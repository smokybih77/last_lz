def main():
    mass = int(input('Масса в кг: '))
    volume = float(input('Обьем погруженной части в метрах кубических: '))
    water = 1000
    g = 10
    swimming = (water * volume * g) / (mass * g)
    archimed = lambda swimming: True if swimming >= 1 else False
    print(archimed(swimming))


if __name__ == "__main__":
    main()