from django.shortcuts import render

from app.models import Brand, Category, Product


def index(request):
    products = Product.objects.all()
    brands = Brand.objects.all()
    categories = Category.objects.all()

    context = {
        "products": products,
        "brands": brands,
        "categories": categories,
    }

    return render(request, "app/index.html", context=context)


def coming_soon(request):
    """
    Заглушка для разделов в разработке.
    """
    return render(request, "app/coming_soon.html", status=200)
