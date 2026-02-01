from django.db import models

# Create your models here.
class  CompanyInfo(models.Model):
    name = models.CharField(max_length=255, verbose_name="Имя")
    about = models.TextField(blank=True, null=True, verbose_name="О вас ")
    logo = models.ImageField(blank=True, null=True, verbose_name="Логотип")
    adreess = models.CharField(max_length=255, blank=True, null=True, verbose_name="Адрес")
    email = models.EmailField(blank=True, null=True, verbose_name="Электронная почта")
    Phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Телефон")
    working_hours = models.CharField(max_length=255, blank=True, null=True, verbose_name="Рабочие часы")

class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информация о компании"