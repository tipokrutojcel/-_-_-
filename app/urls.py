from django.urls import include, path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("brands/", views.brands, name="brands"),
    path("contact/", views.contact, name="contact"),
    path("about/", views.about, name="about"),
    path("terms/", views.terms, name="terms"),
    path("register/", views.register, name="register"),
    path("accounts/", include("django.contrib.auth.urls")),  # login/logout/password
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),
    path("privacy/", views.privacy, name="privacy"),
]
