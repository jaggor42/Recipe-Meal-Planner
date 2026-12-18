# CPS 310 Final Project Starter
## Recipe & Meal Planner

This repository contains the starter code for the CPS 310 final project.

The application currently supports:

- loading recipe data from JSON
- listing all recipes
- searching recipes by name
- filtering recipes by category
- viewing recipe details
- loading basic configuration from `config.json`

This is intentionally a **starter project**, not a finished application.

## Setup

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

## Run Tests

### Windows

```powershell
python -m pytest -v
```

### macOS

```bash
python3 -m pytest -v
```

## Final Project Features

### Search by Ingredient — Completed
Users can search for recipes containing a specific ingredient. The search supports partial matches, ignores capitalization, and handles empty searches.

### Random Meal Suggestion — Completed
Users can receive a randomly selected recipe from the available recipe collection. If no recipes are available, the application displays an appropriate message.

### Scale Recipes by Servings — Planned
Users will be able to adjust the number of servings for a recipe and automatically calculate the required ingredient quantities.

## Development Progress

The project uses GitHub Issues, feature branches, pull requests, and pytest to organize development and verify functionality.

### Testing

The test suite includes the original starter tests and nine additional tests covering ingredient searches and random meal suggestions.

To run the tests:

```bash
python -m pytest -q
```
