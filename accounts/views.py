from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import CustomUser
import time

# 1. Главная страница сайта
def home_view(request):
    return render(request, 'base.html')

# 2. Настройка формы регистрации под Email
class SignUpForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('email',)

def register_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Автоматический вход после регистрации
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/register.html', {'form': form})

# 3. Личный кабинет с имитацией ИИ
@login_required
def dashboard_view(request):
    result = None
    prompt = ""
    if request.method == 'POST':
        prompt = request.POST.get('prompt', '').strip()
        if prompt:
            if request.user.balance_tokens >= 10:
                time.sleep(1)  # Имитация задержки генерации нейросети
                result = f"Текст сгенерирован под ваш запрос: '{prompt}'."
                request.user.balance_tokens -= 10
                request.user.save()
            else:
                result = "Ошибка: У вас недостаточно токенов!"
    return render(request, 'accounts/dashboard.html', {'result': result, 'prompt': prompt})