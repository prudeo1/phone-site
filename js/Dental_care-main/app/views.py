from django.shortcuts import render, redirect
from django.http import HttpResponse
from app.forms import AppointmentForms
from app.models import Appointment

# Create your views here.
def home(request):
    return render(request,'fronted/index.html')
def appointment(request):
    # Check if method is post
    if request.method == "POST":
        # Creating a form instance
        form = AppointmentForms(request.POST)
        print('Instance created')
        if form.is_valid():
            print('Validation check')
            try:
                print('testing1')
                form.save()
                print('testing2')
                return HttpResponse('Success')
            except:
                pass
        
    else:
        form = AppointmentForms()
    return render(request, 'fronted/appointment.html', {'form': form})
    