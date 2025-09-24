
magnet_products = {"молоко", "соль", "сахар", "печенье", "сыр"}
lenta_products = {"печенье", "молоко", "сыр", "сметана"}


missing_products = lenta_products - magnet_products


print("Товары из магазина 'Лента', которые отсутствуют в магазине 'Магнит':")
for product in missing_products:
    print(product)
