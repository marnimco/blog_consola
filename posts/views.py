from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostForm

# Página principal: Sobre mí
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

# Sección Libros

def libros(request):
    libros = Post.objects.filter(
        estado='publicado',
        seccion='libros'
    ).order_by('orden', '-fecha_creacion')

    return render(
        request,
        'posts/libros.html',
        {'libros': libros}
    )

# Sección Poemas

def lista_posts(request):
    publicados = Post.objects.filter(
        estado='publicado',
        seccion='poemas'
    )

    meses = publicados.datetimes(
        'fecha_creacion',
        'month',
        order='DESC'
    )

    posts = publicados.order_by('-fecha_creacion')

    mes_seleccionado = request.GET.get('mes', '')

    if mes_seleccionado:
        try:
            anio, mes = map(int, mes_seleccionado.split('-'))

            if anio < 1 or not 1 <= mes <= 12:
                raise ValueError

            posts = posts.filter(
                fecha_creacion__year=anio,
                fecha_creacion__month=mes
            )
        except ValueError:
            mes_seleccionado = ''

    return render(
        request,
        'posts/lista_posts.html',
        {
            'posts': posts,
            'meses': meses,
            'mes_seleccionado': mes_seleccionado
        }
    )

    posts = Post.objects.filter(
        estado='publicado',
        seccion='poemas'
    ).order_by('-fecha_creacion')

    return render(
        request,
        'posts/lista_posts.html',
        {'posts': posts}
    )

# Ver una publicación individual
def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    return render(
        request,
        'posts/detalle_post.html',
        {'post': post}
    )

# Crear una publicación
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save()
            return redirect('posts:detalle_post', pk=post.pk)

    else:
        form = PostForm()

    return render(
        request,
        'posts/post_form.html',
        {'form': form, 'titulo': 'Crear publicación'}
    )

# Editar una publicación
def editar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():
            post = form.save()
            return redirect('posts:detalle_post', pk=post.pk)

    else:
        form = PostForm(instance=post)

    return render(
        request,
        'posts/post_form.html',
        {'form': form, 'titulo': 'Editar publicación'}
    )

# Eliminar una publicación
def eliminar_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
        seccion = post.seccion
        post.delete()

        if seccion == 'libros':
            return redirect('posts:libros')

        if seccion == 'sobre_mi':
            return redirect('posts:inicio')

        return redirect('posts:lista_posts')

    return render(
        request,
        'posts/post_confirm_delete.html',
        {'post': post}
    )