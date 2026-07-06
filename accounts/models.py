from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    username = None  # Удаляем стандартный username
    email = models.EmailField('Email адрес', unique=True)

    # Поля для коммерческого AI-сервиса
    balance_tokens = models.IntegerField('Баланс токенов', default=100)
    is_premium = models.BooleanField('Премиум статус', default=False)

    USERNAME_FIELD = 'email'  # Логиниться будем по Email
    REQUIRED_FIELDS = []  # Больше обязательных полей нет

    def __str__(self):
        return self.email