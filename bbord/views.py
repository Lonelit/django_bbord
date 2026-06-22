from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from bbord.forms import AdvertForm
from bbord.models import Advert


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