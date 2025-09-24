
magnet_products = {"молоко", "соль", "сахар", "печенье", "сыр"}
perekrestok_products = {"молоко", "творог", "сыр", "сахар", "печенье"}


missing_products = magnet_products - perekrestok_products


print("Товары из магазина 'Магнит', которые отсутствуют в магазине 'Перекресток':")
for product in missing_products:
    print(product)
