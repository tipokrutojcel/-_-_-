from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("products/", views.coming_soon, name="products"),
    path("brands/", views.brands, name="brands"),
    path("contact/", views.contact, name="contact"),
    path("about/", views.about, name="about"),
    path("privacy/", views.coming_soon, name="privacy"),
    path("terms/", views.coming_soon, name="terms"),
    path("register/", views.register, name="register"),
    path("accounts/", include("django.contrib.auth.urls")),  # login/logout/password
]
