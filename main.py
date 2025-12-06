# Create list of three favorite foods
foods = ["pasta", "shrimp", "wings"]

# Ask user for another food
new_food = input("Name another food you like:shrimp ")
foods.append(new_food)

# Print updated list
print("Updated list of foods:", foods)

# Print favorite (first item)
print(f"My favorite food is {foods[0]}.")
