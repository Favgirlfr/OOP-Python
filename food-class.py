# Base class
class Food:
    def __init__(self, name, calories, price):
        self.name = name
        self.calories = calories
        self.price = price

    def eat(self):
        print(f"😋 Enjoying some {self.name}! ({self.calories} calories)")

    def info(self):
        return f"{self.name} - {self.calories} cal - ${self.price}"


# Derived class
class FastFood(Food):
    def __init__(self, name, calories, price, spicy=False, combo=False):
        super().__init__(name, calories, price)
        self.spicy = spicy
        self.combo = combo

    # Polymorphism: override eat method
    def eat(self):
        extra = "🌶️ Spicy!" if self.spicy else "🍔 Classic!"
        if self.combo:
            print(f"🍟 Eating {self.name} combo meal! {extra}")
        else:
            print(f"🍔 Eating {self.name}. {extra}")

    def info(self):
        combo_text = "Combo Meal" if self.combo else "Single Item"
        return f"{super().info()} | {combo_text}"


# Create objects
apple = Food("Apple", 95, 1)
burger = FastFood("Cheeseburger", 550, 5, spicy=True, combo=True)

# Use methods
print(apple.info())
apple.eat()

print("\n" + burger.info())
burger.eat()
