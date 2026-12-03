
from django.shortcuts import render
from .models import Post


def inicio(request):
    biografia = Post.objects.filter(
        estado='publicado',
        seccion='sobre_mi'
    ).first()

    return render(
        request,
        'posts/inicio.html',
        {'biografia': biografia}
    )


def acerca(request):
    return render(request, 'posts/acerca.html')


def libros(request):
    libros = Post.objects.filter(
        estado='publicado',
        seccion='libros'
    ).order_by('-fecha_creacion')

    return render(
        request,
        'posts/libros.html',
        {'libros': libros}
    )


def lista_posts(request):
    posts = Post.objects.filter(
        estado='publicado',
        seccion='poemas'
    ).order_by('-fecha_creacion')

    return render(
        request,
        'posts/lista_posts.html',
        {'posts': posts}
    )