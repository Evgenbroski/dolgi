
stores = ["Магнит", "Пятерочка", "Перекресток", "Лента"]


stores_without_sour_cream = ["Магнит", "Пятерочка", "Перекресток"]


store_with_sour_cream = "Лента"


def check_sour_cream_availability(stores):
    for store in stores:
        if store in stores_without_sour_cream:
            print(f"Сметану нельзя приобрести в магазине: {store}")
        else:
            print(f"Сметану можно приобрести в магазине: {store}")


check_sour_cream_availability(stores)
