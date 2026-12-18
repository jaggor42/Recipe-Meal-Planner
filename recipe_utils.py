"""Utility functions for the Recipe & Meal Planner."""

import json
import random
from copy import deepcopy

def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]


def search_by_ingredient(recipes, ingredient):
    """Return recipes containing the requested ingredient."""
    ingredient = ingredient.strip().lower()

    if not ingredient:
        return []

    return [
        recipe
        for recipe in recipes
        if any(
            ingredient in item["name"].lower()
            for item in recipe["ingredients"]
        )
    ]


def suggest_random_meal(recipes):
    """Return a random recipe or None if no recipes exist."""
    if not recipes:
        return None

    return random.choice(recipes)

def scale_recipe(recipe, servings):
    """Scale ingredient quantities to the requested servings."""
    if type(servings) is not int or servings <= 0:
        raise ValueError("Servings must be a positive integer.")

    if recipe["servings"] <= 0:
        raise ValueError("Original servings must be positive.")

    scaled = deepcopy(recipe)
    factor = servings / recipe["servings"]

    scaled["servings"] = servings

    for ingredient in scaled["ingredients"]:
        ingredient["quantity"] = round(
            ingredient["quantity"] * factor, 3
        )

    return scaled