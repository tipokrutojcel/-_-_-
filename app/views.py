from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Brand, Category, Product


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


def contact(request):
    """Страница контактов."""
    return render(request, "app/contact.html")


def about(request):
    """Страница 'О нас'."""
    return render(request, "app/about.html")


def brands(request):
    """Список брендов."""
    qs = Brand.objects.all()
    return render(request, "app/brands.html", {"brands": qs})


def register(request):
    """Регистрация: после успешной регистрации пользователь автоматически логинится."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Автоматический вход
            username = form.cleaned_data.get("username")
            raw_password = form.cleaned_data.get("password1")
            user = authenticate(request, username=username, password=raw_password)
            if user is not None:
                login(request, user)
                return redirect(reverse("index"))
            return redirect(reverse("login"))
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, "app/product_detail.html", {"product": product})


def terms(request):
    return render(request, "app/terms.html")


def privacy(request):
    return render(request, "app/privacy.html")
