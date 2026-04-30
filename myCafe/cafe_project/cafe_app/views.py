from django.shortcuts import render, get_object_or_404, redirect
from .models import Cafe
from .forms import CafeForm, ReviewForm

def cafe_list(request):
    cafes = Cafe.objects.order_by('-created_at')
    return render(request, 'cafe_list.html', {'cafes': cafes})

def cafe_new(request):
    if request.method == "POST":
        form = CafeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cafe_list')
    else:
        form = CafeForm()
    return render(request, 'cafe_form.html', {'form': form})
