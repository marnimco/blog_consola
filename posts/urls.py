from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    # Secciones del portfolio
    path('', views.inicio, name='inicio'),
    path('libros/', views.libros, name='libros'),
    path('poemas/', views.lista_posts, name='lista_posts'),

    # Crear una publicación
    path('publicaciones/crear/', views.crear_post, name='crear_post'),

    # Ver una publicación individual
    path('publicaciones/<int:pk>/', views.detalle_post, name='detalle_post'),

    # Editar una publicación
    path('publicaciones/<int:pk>/editar/', views.editar_post, name='editar_post'),

    # Eliminar una publicación
    path('publicaciones/<int:pk>/eliminar/', views.eliminar_post, name='eliminar_post'),
]
