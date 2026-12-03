from collections import defaultdict, deque


class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]],
                       supplies: list[str]) -> list[str]:
        dependents = defaultdict(list)
        missing = [len(required) for required in ingredients]
        for recipe_index, required in enumerate(ingredients):
            for ingredient in required:
                dependents[ingredient].append(recipe_index)

        available = deque(supplies)
        possible = []
        while available:
            ingredient = available.popleft()
            for recipe_index in dependents[ingredient]:
                missing[recipe_index] -= 1
                if missing[recipe_index] == 0:
                    recipe = recipes[recipe_index]
                    possible.append(recipe)
                    available.append(recipe)
        return possible
