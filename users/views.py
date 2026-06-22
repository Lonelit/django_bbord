from django.shortcuts import render, redirect
from .forms import CustomUserCreationForm
from django.contrib.auth import login

def register_view(request):
    """
    Регистрация пользователя
    Если метод GET - пустая форма показываем
    Если метод Post - проверяем данные, сохраняем пользователя и сразу авторизуем его через login()

    """
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            #сразу авторизуем пользователя
            login(request, user)
            return redirect('bbord:advert_detail')
    else:
        form = CustomUserCreationForm()

    context = {"form": form}
    return render(request, 'users/register.html', context=context)
