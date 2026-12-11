from django.contrib import admin
from .models import FitnessClass, Booking

@admin.register(FitnessClass)
class FitnessClassAdmin(admin.ModelAdmin):
    prepopulated_fields = { 'slug': ('title',)}

admin.site.register(Booking)