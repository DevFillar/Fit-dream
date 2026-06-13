# This is a calculator of calories in product per n grams

def calculatorOfCalories(caloriesPer100g, gramsOfProduct):
    # Calories per 1 gramm
    caloriesPer1g = caloriesPer100g / 100

    # Calories in product
    caloriesInProduct = caloriesPer1g * gramsOfProduct


    return caloriesInProduct