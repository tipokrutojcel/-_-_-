from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("products/", views.coming_soon, name="products"),
    path("brands/", views.coming_soon, name="brands"),
    path("contact/", views.coming_soon, name="contact"),
    path("about/", views.coming_soon, name="about"),
    path("privacy/", views.coming_soon, name="privacy"),
    path("terms/", views.coming_soon, name="terms"),
]
