# CPS 310 Final Project — Checkpoint 1 Reflection

## 1. Feature Selection

- **Recipe Management:** Search by Ingredient
- **Meal Planning:** Random Meal Suggestion
- **Grocery / Calculations:** Scale Recipes by Servings

I chose these three features because I felt like they would work well together and make the application more useful. Someone could search for recipes based on ingredients they already have, get a random meal suggestion if they don't know what to make, and adjust the ingredients depending on how many people they're cooking for.

## 2. Current Progress

The two features I have implemented so far are Search by Ingredient and Random Meal Suggestion. The ingredient search allows users to search for recipes without having to worry about capitalization or entering the entire ingredient name. The random meal suggestion selects a recipe from the available recipes and displays a message if there aren't any recipes available.

## 3. Most Difficult Feature

So far, the Random Meal Suggestion feature gave me the most trouble because I encountered an import error while trying to run the application and tests. Although the function itself wasn't necessarily difficult, I had to make sure it was properly defined and imported across the different Python files.

## 4. GitHub Issues

I created three GitHub Issues:

- Issue #1 — Implement Search by Ingredient
- Issue #2 — Implement Random Meal Suggestion
- Issue #3 — Implement Scale Recipes by Servings

The Issues helped me separate the project into smaller tasks instead of trying to implement everything at once. They also allowed me to connect each feature to its corresponding pull request.

## 5. Branch / Pull Request

The `feature/search-by-ingredient` branch and pull request #4 represent my development process. I implemented the ingredient search function, added it to the application menu, and created five tests. Keeping this work outside of `main` allowed me to test the feature before merging it into the stable version of the project.

## 6. Meaningful Commit

Commit `94b0403`, titled "Implement ingredient search with five pytest tests," is one of my meaningful commits. It included the implementation of the ingredient search, the changes to the application menu, and the tests for that feature. I felt like it made sense to keep these changes together because they were all directly related to the same functionality.

## 7. Testing

I added five tests for ingredient searching and four tests for random meal suggestions. The ingredient search tests verify matching ingredients, partial matches, capitalization, unsuccessful searches, and empty input. The random meal tests verify multiple recipes, a single recipe, an empty collection, and that the original collection isn't modified.

The project originally had seven tests and now has 16, all of which pass.

## 8. Bug or Mistake

One mistake I made was importing `suggest_random_meal` into `app.py` and `test_recipe_utils.py` before properly defining the function in `recipe_utils.py`. When I ran pytest, it returned an ImportError and couldn't collect the tests. I fixed the issue by defining the function in the correct file and making sure the random module was imported. After fixing it, the tests passed.

## 9. Current Code Quality

One part of the code I would improve is how the application handles invalid input. Although the new features handle empty searches and empty recipe collections, I would like to make the application more consistent when handling unexpected user input throughout the different menu options.

## 10. Remaining Plan

My next step is to implement Scale Recipes by Servings and create tests that verify the ingredient calculations. I also need to configure Docker and GitHub Actions, review the project for potential security and privacy concerns, update the documentation, and complete the final reflection. I plan to continue using separate feature branches and pull requests throughout the remaining development.