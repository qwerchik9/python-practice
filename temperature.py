def to_celsius(value, scale):
    """Переводит температуру из заданной шкалы в градусы Цельсия."""
    if scale == "C":
        result = value
    elif scale == "F":
        result = (value - 32) * 5 / 9
    elif scale == "K":
        result = value - 273.15
    else:
        result = None
    return result


def celsius_to_fahrenheit(celsius):
    """Переводит градусы Цельсия в градусы Фаренгейта."""
    result = celsius * 9 / 5 + 32
    return result


def celsius_to_kelvin(celsius):
    """Переводит градусы Цельсия в кельвины."""
    result = celsius + 273.15
    return result


def convert_temp(value, scale):
    """Возвращает словарь с температурой во всех трёх шкалах или None."""
    celsius = to_celsius(value, scale)
    if celsius is None or celsius < -273.15:
        result = None
    else:
        result = {"C": round(celsius, 2),
                  "F": round(celsius_to_fahrenheit(celsius), 2),
                  "K": round(celsius_to_kelvin(celsius), 2)}
    return result


def read_float(message):
    """Запрашивает число, пока не будет введено корректное значение."""
    while True:
        try:
            return float(input(message).replace(",", "."))
        except ValueError:
            print("Ошибка! Введите число.")


def main():
    """Главная часть программы: запрос данных и вывод результата."""
    print("--- Конвертер температуры ---")
    value = read_float("Введите значение температуры: ")
    scale = input("Введите шкалу (C, F или K): ").strip().upper()

    result = convert_temp(value, scale)

    if result is None:
        print("Ошибка! Неизвестная шкала или температура ниже "
              "абсолютного нуля.")
    else:
        print(f"Цельсий:    {result['C']} °C")
        print(f"Фаренгейт:  {result['F']} °F")
        print(f"Кельвин:    {result['K']} K")


if __name__ == "__main__":
    main()
