from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import FitnessClass, Booking
from .forms import BookingForm
from django.db.models import Avg, Count, Sum, IntegerField, Q
from django.db.models.functions import Round, Cast
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone

def index(request):
    classes = FitnessClass.objects.annotate(actives_count=Count("bookings", filter=Q(bookings__status="active")))
    search_text = request.GET.get("text", "").strip()
    category = request.GET.get("category", "all")

    if category != "all":
        classes = classes.filter(category=category)
    if search_text != "":
        classes = classes.filter(title__icontains=search_text)

    stats = classes.aggregate(
        count=Count("id"),
        spots_sum=Sum("available_spots"),
        spots_avg=Cast(Round(Avg("available_spots")), output_field=IntegerField())
    )

    context = {
        "classes": classes,
        "search_text": search_text,
        "category_selected": category,
        "stats": stats
    }
    return render(request, 'app/index.html', context)

@login_required 
def class_detail(request, pk, slug):
    fclass = get_object_or_404(FitnessClass, pk=pk, slug=slug)

    if fclass.available_spots > 0:
        spots = fclass.available_spots
    else:
        spots = "Мест нет"

    error = ""
    if request.method == "POST":
        form = BookingForm(request.POST)
        if fclass.start <= timezone.now():
            error = "Тренировка уже началась"
        elif fclass.available_spots == 0:
            error = "В тренировке закончились места"  
        elif Booking.objects.filter(fitness_class=fclass, user=request.user):
            error = "Вы уже записаны на эту тренировку"
        elif form.is_valid():
            booking = form.save(commit=False)
            booking.fitness_class = fclass
            booking.user = request.user
            booking.save()
        else:
            error = "Некорректная форма"
    else:
        form = BookingForm()

    context = {
        "fclass": fclass,
        "spots": spots,
        "form": form,
        "error": error
    }
    return render(request, 'app/class_detail.html', context)

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    context = {
        "form": form
    }
    return render(request, 'app/register.html', context)

def accounts_profile(request):
    context = {
        "user": request.user
    }
    return render(request, 'app/account_profile.html', context)
