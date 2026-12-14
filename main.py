
import json
from urllib.request import urlopen
from urllib.parse import quote


def dish_fetch(num):
    dishes = {
        1: "Bandeja paisa",
        2: "Ajiaco",
        3: "Arepa",
        4: "Sancocho",
        5: "Lechona",
        6: "Empanadas colombianas",
        7: "Arroz con coco",
        8: "Tamal colombiano",
        9: "Changua",
        10: "Patacones"
    }

    if not isinstance(num, int) or isinstance(num, bool) or num < 1:
        return None

    dish_name = dishes.get(num, f"Plato colombiano número {num}")

    result = {
        "id": num,
        "name": dish_name,
        "category": "Plato típico colombiano",
        "area": "Colombia",
        "instructions": "Información no disponible."
    }

    try:
        url = (
            "https://www.themealdb.com/api/json/v1/1/search.php?s="
            + quote(dish_name)
        )

        with urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        meals = data.get("meals")

        if meals:
            meal = meals[0]
            api_area = meal.get("strArea")

            result["api_name"] = meal.get("strMeal")

            if api_area == "Colombian":
                result["category"] = meal.get("strCategory") or result["category"]
                result["area"] = "Colombia"
                result["instructions"] = (
                    meal.get("strInstructions") or result["instructions"]
                )

    except Exception:
        result["api_status"] = "API no disponible"

    return result


def main():
    print("¡Bienvenido al menú de platos típicos colombianos!")
    print("\nEstos son nuestros platos disponibles:\n")

    for num in range(1, 11):
        dish = dish_fetch(num)
        print(f'{dish["id"]}. {dish["name"]}')

    while True:
        print("\n¿Qué plato deseas consultar?")
        print("Escribe un número del 1 al 10.")
        print("Escribe 0 para salir.")

        try:
            option = int(input("\nTu elección: "))

            if option == 0:
                print("¡Gracias por visitar nuestro menú colombiano!")
                break

            if option < 1 or option > 10:
                print("Opción no válida. Intenta nuevamente.")
                continue

            dish = dish_fetch(option)

            print("\n--- Información del plato ---")
            print(f'Nombre: {dish["name"]}')
            print(f'Categoría: {dish["category"]}')
            print(f'País de origen: {dish["area"]}')
            print(f'Descripción: {dish["instructions"]}')

        except ValueError:
            print("Por favor, ingresa un número válido.")

if __name__ == "__main__":
    main()
