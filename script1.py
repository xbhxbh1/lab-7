import requests


def get_nbu_eur_rate():
    # 2. Отримати дані від сервера НБУ
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"
    response = requests.get(url)

    # Перетворюємо JSON на об'єкти Python (список словників)
    data = response.json()

    # 3. Оптимізувати структуру даних
    # Перетворюємо список на словник словників, де ключ - код валюти (cc)
    rates_dict = {item['cc']: item for item in data}

    # 4. Отримати значення курсу валюти
    # Отримуємо числове значення курсу для євро
    eur_rate = rates_dict['EUR']['rate']

    return float(eur_rate)


def main():
    print("--- Калькулятор вимог Дія Сіті (Оновлений) ---")

    try:
        # Отримуємо актуальний курс
        eur_rate = get_nbu_eur_rate()
        print(f"Актуальний курс НБУ: 1 EUR = {eur_rate} грн")
    except requests.exceptions.RequestException as e:
        print("Помилка при підключенні до API НБУ. Перевірте з'єднання з інтернетом.")
        return
    except KeyError:
        print("Помилка обробки даних: структура відповіді API змінилася.")
        return

    # Ручне введення даних з клавіатури
    input_data = input("Введіть нараховані зарплати працівників (у гривнях) через пробіл: ")

    if not input_data.strip():
        print("Дані не введено. Програму завершено.")
        return

    # Перетворення введеного рядка на список чисел
    salaries = [float(x) for x in input_data.split()]

    # 5. Розрахунок та порівняння
    average_salary = sum(salaries) / len(salaries)
    target_salary_uah = 1200 * eur_rate

    print("-" * 45)
    print(f"Середня зарплата на підприємстві: {average_salary:.2f} грн")
    print(f"Цільовий еквівалент 1200 євро:    {target_salary_uah:.2f} грн")
    print("-" * 45)

    if average_salary >= target_salary_uah:
        print("✅ Підприємство ВІДПОВІДАЄ вимогам податкового режиму Дія Сіті.")
    else:
        print("❌ Підприємство НЕ ВІДПОВІДАЄ вимогам податкового режиму Дія Сіті.")


if __name__ == "__main__":
    main()
