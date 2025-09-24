from django import forms  
from app.models import Appointment
from django.forms import fields

class AppointmentForms(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = "__all__"

        widgets = {
            #custom widget for date field
            "preferred_date": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": 'w-full px-4 py-2 border border-gray-300 rounded-md'
                    'shadow-sm' 'focus: outline-none focus:ring-blue-500'
                    'focus:border-blue-500 bg -white'
                }
            ),
        }

        