# by Kami Bigdely
# REFACTORED:
# 1. Extracted a 'Recipe' class to replace the dictionary of lists.
#    This eliminates "magic indices" like value[0] and value[5].
# 2. Moved the printing logic from the main script into a 'display'
#    method within the 'Recipe' class (using the 'Move Method' technique).

class Recipe:
    def __init__(self, name, prep_time, is_vegetarian, food_type, cuisine, ingredients, instructions):
        self.name = name
        self.prep_time = prep_time
        self.is_vegetarian = is_vegetarian
        self.food_type = food_type
        self.cuisine = cuisine
        self.ingredients = ingredients
        self.instructions = instructions

    def display(self):
        """Prints the recipe's details in a clean format."""
        print("Name:", self.name)
        print(f"Prep time: {self.prep_time} mins")
        print("Is Veggie?", 'Yes' if self.is_vegetarian else "No")
        print("Food Type:", self.food_type)
        print("Cuisine:", self.cuisine)
        
        # Nicer way to print the ingredient list
        print("Ingredients:", ', '.join(self.ingredients))
        
        print("Instructions:", self.instructions)


# The 'foods' dictionary is now a list of 'Recipe' objects.
# This data structure is much more readable and maintainable.
recipes = [
    Recipe(
        name='butternut squash soup',
        prep_time=45,
        is_vegetarian=True,
        food_type='soup',
        cuisine='North African',
        ingredients=[
            'butter squash', 'onion', 'carrot', 'garlic', 'butter',
            'black pepper', 'cinnamon', 'coconut milk'
        ],
        instructions=(
            '1. Grill the butter squash, onion, carrot and garlic in the oven until '
            'they get soft and golden on top. 2. Put all in blender with '
            'butter and coconut milk. Blend them till they become puree. Then move '
            'the content into a pot. Add coconut milk. Simmer for 5 mintues.'
        )
    ),
    Recipe(
        name='shirazi salad',
        prep_time=5,
        is_vegetarian=True,
        food_type='salad',
        cuisine='Iranian',
        ingredients=['cucumber', 'tomato', 'onion', 'lemon juice'],
        instructions=(
            '1. dice cucumbers, tomatoes and onions 2. put all into a bowl '
            '3. pour lemon juice 3. add salt 4. Mixed them thoroughly'
        )
    ),
    Recipe(
        name='Home-made Beef Sausage',
        prep_time=60,
        is_vegetarian=False,
        food_type='deli',
        cuisine='All',
        ingredients=[
            'sausage casing', 'regular ground beef', 'garlic',
            'corriander seeds', 'black pepper seeds', 'fennel seed', 'paprika'
        ],
        instructions=(
            '1. In a blender, blend corriander seeds, black pepper seeds, fennel '
            'seeds and garlic to make the seasonings. 2. In a bowl, mix ground '
            'beef with the seasoning. 3. Add all the content to a sausage stuffer. '
            "Put the casing on the stuffer funnel. Rotate the stuffer's handle "
            '(or turn it on) to make your yummy sausages!'
        )
    )
]

# The main loop is now simple, clean, and has a single responsibility.
for recipe in recipes:
    recipe.display()
    print("***")