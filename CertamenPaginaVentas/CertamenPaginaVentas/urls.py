from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("faq/", views.faq, name="faq"),
    path("gallery/", views.gallery, name="gallery"),
    path("audifonos/", views.audifonos, name="audifonos"),
    path("componentes/", views.componentes, name="componentes"),
    path("monitores/", views.monitores, name="monitores"),
    path("consolas/", views.consolas, name="consolas"),
    path("checkout/", views.checkout, name="checkout"),
    path("Perifericos/", views.Perifericos, name="Perifericos"),
]
