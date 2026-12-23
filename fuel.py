""" Метод рассчитывает расход топлива на маршрут и стоимость поездки,
при некорректных данных возвращает None """
def calculate_trip(distance, consumption, price):
    # Проверка: все значения должны быть положительными
    if distance <= 0 or consumption <= 0 or price <= 0:
        return None

    fuel = distance * consumption / 100  # Литров топлива на весь маршрут
    cost = fuel * price  # Стоимость поездки
    return round(fuel, 2), round(cost, 2)


""" Метод запрашивает данные о поездке и выводит результат расчёта """
def main():
    try:
        distance = float(input("Введите длину маршрута (км): "))
        consumption = float(input("Введите расход топлива (л на 100 км): "))
        price = float(input("Введите цену литра топлива (руб.): "))
    except ValueError:
        # Введено не число
        print("Ошибка: необходимо ввести числа")
        return

    result = calculate_trip(distance, consumption, price)

    if result is None:
        print("Ошибка: длина маршрута, расход и цена топлива должны быть положительными")
        return

    fuel, cost = result
    print(f"Потребуется топлива: {fuel:.2f} л")
    print(f"Стоимость поездки: {cost:.2f} руб.")


if __name__ == "__main__":
    main()
