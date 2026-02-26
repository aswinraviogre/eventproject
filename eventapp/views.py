
from django.shortcuts import render
from .models import Event
from .forms import BookingForm

def index(request):
	return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def events(request):
    dict = {
        'name': 'EventProject',
        'description': 'Your one-stop solution for all event management needs.',
    }
    events = Event.objects.all()
    return render(request, 'events.html', {'events': events, 'dict': dict})
def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'booking_success.html')
    form = BookingForm()
    dict_form = {
        'form': form
    }


    return render(request, 'booking.html', dict_form)      
def contact(request):
    return render(request, 'contact.html')


from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.shortcuts import redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    return redirect('index')
        