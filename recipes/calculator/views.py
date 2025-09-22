from django.http import HttpResponse
from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },

}


# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
def recipe_view(request,dish):
    recipe = DATA.get(dish)
    if not recipe:
        return HttpResponse(f"Рецепт {dish} не найден")
    servings_str = request.GET.get('servings', '1')
    try:
        servings = int(servings_str)
        if servings <= 0:
            servings = 1
    except ValueError:
        servings = 1

    # Умножаем ингредиенты на количество порций
    recipe_scaled = {ingredient: amount * servings for ingredient, amount in recipe.items()}

    # Контекст для шаблона
    context = {
        'recipe_name': dish,
        'recipe': recipe_scaled
    }
    return render(request, 'calculator/index.html',context)
