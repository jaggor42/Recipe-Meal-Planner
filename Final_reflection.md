# CPS 310 Final Project — Final Reflection

## 1. Project Summary

The three features I chose were Search by Ingredient, Random Meal Suggestion, and Scale Recipes by Servings. The ingredient search allows users to find recipes based on ingredients they already have without worrying about capitalization. Random Meal Suggestion allows users to receive a randomly selected recipe if they don't know what to make. Scale Recipes by Servings automatically adjusts ingredient quantities depending on how many servings the user wants.

## 2. Feature Challenge

The most difficult feature was Scale Recipes by Servings because there were more situations I needed to consider compared to the other two features. I needed to make sure the calculations worked when increasing or decreasing servings, including fractional ingredient quantities. I also needed to prevent invalid serving values and make sure the original recipe wasn't modified.

## 3. Git Workflow

The `feature/search-by-ingredient` branch and pull request #4 represent my development process. I implemented the ingredient search, updated the application menu, and added five tests. I separated this work from main because I wanted to make sure the new functionality worked without affecting the stable version of the application.

## 4. Commit Quality

One commit I consider meaningful is "Implement ingredient search with five pytest tests." This commit included the function, the application menu changes, and the tests associated with the feature. I think it was a useful commit because all the changes were related to one specific feature, making it easier for another developer to understand what was changed and why.

## 5. Testing Confidence

The test that gives me the most confidence is `test_scale_recipe_preserves_original`. Although calculating the correct ingredient quantities is important, I also wanted to make sure scaling a recipe wouldn't permanently change the original recipe. This test verifies that the original servings and ingredient quantities remain unchanged.

## 6. Testing Curveball

Both things could be true because passing tests only verifies the situations that were included in the test suite. A user could enter something unexpected or use the application in a way that wasn't considered when writing the tests. I would try to reproduce the issue, identify what caused it, and create a new test that verifies the behavior before fixing it.

## 7. Regression

One mistake I encountered was forgetting to import pytest after adding parameterized tests for invalid serving values. When I ran the tests, I received a NameError because pytest wasn't defined. The test suite couldn't finish collecting the tests. I fixed the issue by adding the missing import and running the tests again. Although this was a test collection error rather than a regression in application functionality, it demonstrated the importance of running tests after making changes.

## 8. Docker

A requirements.txt file documents the Python dependencies needed for the application, but it doesn't guarantee that everyone is using the same Python version or operating environment. Docker would allow the application and its dependencies to run inside a consistent environment. Unfortunately, I did not have enough time to complete and verify the Docker setup before submission but I heard it wasn't working for most people regardless.

## 9. Docker Curveball

The first thing I would investigate is whether all the necessary project files were copied into the container, especially recipes.json and config.json. The second thing I would investigate is whether the Python version and dependencies inside the container are compatible with the application. Something working on my computer doesn't necessarily mean the same environment exists inside Docker.

## 10. Continuous Integration

When a commit is pushed to GitHub, a configured GitHub Actions workflow can automatically start based on the repository event. The workflow would check out the repository, set up Python, install the required dependencies, and execute pytest. GitHub would then report whether the workflow passed or failed. I understand this process, although I did not finish verifying a CI workflow for this project before submission.

## 11. CI Curveball

A green CI result proves that the steps included in the workflow completed successfully in the configured environment. It does not prove that the application is completely free of bugs, security vulnerabilities, or unexpected behavior. The reliability of CI also depends on how thorough the tests and other automated checks are.

## 12. AI-Assisted Development

I used ChatGPT to help implement the three features and develop pytest tests. One suggestion I accepted was using deepcopy when scaling recipes. This allowed the application to adjust ingredient quantities without modifying the original recipe. I verified this suggestion by running tests that checked whether the original recipe remained unchanged.

## 13. AI Judgment

One suggestion I would not trust without further verification is automatically generated test code. While AI can generate several tests quickly, that doesn't necessarily mean the tests are correct or cover every important situation. During development, I encountered missing imports that prevented the tests from running. This reinforced why I needed to review the suggested code and execute it instead of assuming it would work.

## 14. Security & Privacy

Another point about security and privacy which I thought about is leaking data on github. There is no need for password or api key or any other user information to run the app. Also separating config from code and ignoring some files with .gitignore can help to avoid this problem. Security check could be another improvement.

## 15. Professional Handoff

The README explains the purpose of the application, its features, and how to install the dependencies, run the application, and execute the tests. The GitHub Issues, branches, pull requests, and commit history also allow another developer to understand how the project progressed. The automated tests would help another developer make changes while checking that existing functionality continues to work.

## 16. Final Self-Assessment

I'm most proud of completing all three features while maintaining the existing functionality and expanding the original test suite. I also feel like I have a better understanding of how GitHub Issues, branches, pull requests, and testing work together compared to the beginning of the semester.

If I started WAY earlier, I would prioritize completing Docker and continuous integration, followed by expanding the tests to cover more of the application's user interface. I would also spend more time reviewing security and improving how the application handles unexpected input.