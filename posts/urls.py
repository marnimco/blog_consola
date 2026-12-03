
from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('libros/', views.libros, name='libros'),
    path('poemas/', views.lista_posts, name='lista_posts'),
]