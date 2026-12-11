from django.db import models
from django.conf import settings

class FitnessClass(models.Model):
    CATEGORY_CHOICES = [
        ("yoga", "Йога"),
        ("pilates", "Пилатес"),
        ("stretching", "Растяжка")
    ]
    title = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=100, unique=True)
    category = models.CharField(choices=CATEGORY_CHOICES)
    trainer_name = models.CharField(max_length=50)
    start = models.DateTimeField()
    available_spots = models.IntegerField()

    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ('start',)
        verbose_name = "Тренировка"
        verbose_name_plural = "Тренировки"

class Booking(models.Model):
    STATUS_CHOICES = [
        ("active", "Активна"),
        ("cancelled", "Отменена")
    ]
    fitness_class = models.ForeignKey(FitnessClass, on_delete=models.CASCADE, related_name="bookings")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    comment = models.TextField(blank=True)
    created_at = models.DateField(auto_now_add=True)
    status = models.CharField(choices=STATUS_CHOICES, default="active")
    
    def __str__(self):
        return f"{self.fitness_class.title} + {self.user}"
    
    class Meta:
        verbose_name = "Запись"
        verbose_name_plural = "Записи"