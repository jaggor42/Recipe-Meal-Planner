"""Tests for the starter Recipe & Meal Planner."""

import json

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, search_by_ingredient, suggest_random_meal


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample


def test_search_by_ingredient_finds_match():
    recipes = [
        {"name": "Chicken Pasta", "ingredients": [{"name": "Chicken"}]},
        {"name": "Salad", "ingredients": [{"name": "Lettuce"}]},
    ]
    assert search_by_ingredient(recipes, "chicken") == [recipes[0]]


def test_search_by_ingredient_partial_match():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "Olive Oil"}]}
    ]
    assert search_by_ingredient(recipes, "olive") == recipes


def test_search_by_ingredient_case_insensitive():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "Tomato"}]}
    ]
    assert search_by_ingredient(recipes, "TOMATO") == recipes


def test_search_by_ingredient_no_match():
    recipes = [
        {"name": "Salad", "ingredients": [{"name": "Lettuce"}]}
    ]
    assert search_by_ingredient(recipes, "chicken") == []


def test_search_by_ingredient_empty_input():
    recipes = [
        {"name": "Salad", "ingredients": [{"name": "Lettuce"}]}
    ]
    assert search_by_ingredient(recipes, "   ") == []


def test_random_meal_multiple_recipes():
    recipes = [
        {"name": "Chicken Pasta"},
        {"name": "Salad"},
        {"name": "Tacos"},
    ]
    assert suggest_random_meal(recipes) in recipes


def test_random_meal_single_recipe():
    recipes = [{"name": "Chicken Pasta"}]
    assert suggest_random_meal(recipes) == recipes[0]


def test_random_meal_empty_list():
    assert suggest_random_meal([]) is None


def test_random_meal_preserves_recipes():
    recipes = [{"name": "Pasta"}, {"name": "Salad"}]
    original = recipes.copy()

    suggest_random_meal(recipes)

    assert recipes == original