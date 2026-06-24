from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Q, Count

from bbord.forms import AdvertForm
from bbord.models import Advert, Category, Tag


def advert_create(request):
    if request.method =="POST":
        form = AdvertForm(request.POST, request.FILES)
        if form.is_valid():
            advert = form.save(commit=False)
            advert.author = request.user
            advert.save()
            form.save_m2m()
            messages.success(request, 'Объявление создано!')
            return redirect(advert.get_absolute_url())
    else:
        form = AdvertForm()
    return render(request,
                 'bbord/advert_form.html',
                  context={'form': form, 'title': 'Новое объявление'})

def advert_detail(request, pk):
    advert = get_object_or_404(
        Advert.objects.select_related('author', 'category').prefetch_related('tags','likes'),
        pk=pk,
    )
    return render(request, 'bbord/advert_detail.html', context={'advert': advert})

def advert_list(request):
    """
    Главная страниуа со списком объявлений
    -поиск по заголовку и тексту
    -фильтрация по автору, категории и тегу
    сортировка по дате, зоголовку и кол-ву лайков

    """
    # получаем все посты из БД
    # select_related (поля ForeignKey)
    # prefetch_related (поля ManytoMany)
    adverts = Advert.objects.select_related('author', 'category').prefetch_related('tags', 'likes')


    # получение из форм HTML запроса в GET-запросе
    query = request.GET.get('q', '').strip()
    author_id = request.GET.get('author','')
    category_id = request.GET.get('category','')
    tag_id = request.GET.get('tag','')
    sort = request.GET.get('sort','-created_at')

    if query:
        adverts = adverts.filter(Q(title__icontains=query) | Q(text__icontains=query))
        # __icontains регистронезависимое содержимое

    if author_id:
        adverts = adverts.filter(author_id=author_id)

    if category_id:
        adverts = adverts.filter(category_id=category_id)

    if tag_id:
        adverts = adverts.filter(tags__id=tag_id)

    # annotate добавляет каждому посту вычесленное поле likes.count
    # по нему можно сортировать список
    adverts = adverts.annotate(likes_count=Count('likes'))

    allowed_sort_fields = {
        '-created_at': '-created_at',
        'created_at': 'created_at',
        'title': 'title',
        '-title': '-title',
        '-likes': '-likes_count',
        'likes': 'likes_count',
    }
    adverts = adverts.order_by(allowed_sort_fields.get(sort), '-created_at')

    context = {
        'adverts': adverts,
        'query': query,
        'categories': Category.objects.all(),
        'authors': get_user_model().objects.all().order_by('username'),
        'tags': Tag.objects.all(),
        'selected_author':author_id,
        'selected_category':category_id,
        'selected_tag':tag_id,
        'selected_sort':sort
    }
    return render(request, template_name='bbord/advert_list.html', context=context)