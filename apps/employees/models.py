from django.db import models

# Create your models here.
class Info(models.Model):
    first_name = models.CharField(max_length=50,verbose_name="Имя")
    last_name = models.CharField(max_length=50,verbose_name="Фамилия")
    position = models.CharField(max_length=100,verbose_name="Должность")
    salary = models.IntegerField(verbose_name="Зарплата")
    created_at = models.TimeField(verbose_name="Дата и время создания")
    
    class Meta:
        verbose_name = "Базовая информация"
        verbose_name_plural = "Базовая информация"    