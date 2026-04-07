class Footwear:
    def __init__(self, category, kind, shade, cost, brand, size_value):
        self.category = category      # чоловіче / жіноче
        self.kind = kind              # тип (кросівки, чоботи...)
        self.shade = shade            # колір
        self.cost = cost              # ціна
        self.brand = brand            # виробник
        self.size_value = size_value  # розмір

    def change_price(self, new_price):
        self.cost = new_price

    def change_color(self, new_color):
        self.shade = new_color

    def get_info(self):
        return f"{self.brand} | {self.kind} | {self.shade} | Розмір: {self.size_value} | {self.cost} грн"

    def __repr__(self):
        return self.get_info()


class CookingRecipe:
    def __init__(self, name, creator, category, text, video, products, cuisine):
        self.name = name
        self.creator = creator
        self.category = category
        self.text = text
        self.video = video
        self.products = products[:]   # копія списку
        self.cuisine = cuisine

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)

    def show_products(self):
        return ", ".join(self.products)

    def full_info(self):
        return (
            f"Назва: {self.name}\n"
            f"Автор: {self.creator}\n"
            f"Тип: {self.category}\n"
            f"Кухня: {self.cuisine}\n"
            f"Інгредієнти: {self.show_products()}\n"
            f"Опис: {self.text}\n"
            f"Відео: {self.video}"
        )


def main():
    shoes = Footwear("чоловіче", "кросівки", "чорний", 2500, "Nike", 42)
    print(shoes)

    shoes.change_price(2200)
    print("Після зміни ціни:", shoes)

    recipe = CookingRecipe(
        "Борщ",
        "Іван",
        "перша страва",
        "Зварити бульйон і додати овочі",
        "youtube.com/...",
        ["буряк", "картопля", "м'ясо"],
        "українська"
    )

    recipe.add_product("сметана")
    print("\n", recipe.full_info())


if __name__ == "__main__":
    main()