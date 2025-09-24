from django.db import models
import uuid

# Create your models here.
class Appointment (models.Model): #The choice field 

    GENERAL_CHECKUP = 'general_checkup'
    TEETH_CLEANING = 'teeth_cleaning'
    TEETH_WHITENING = 'teeth_whitening'
    DENTAL_IMPLANTS = 'dental_implants'
    ROOT_CANAL = 'root_canal'
    OTHER = 'other'

    SERVICE_TYPE =[
        (GENERAL_CHECKUP, 'general_checkup'),
         (TEETH_CLEANING, 'teeth_cleaning'),
          (TEETH_WHITENING, 'teeth_whitening'),
           (DENTAL_IMPLANTS, 'dental_implants'),
            (ROOT_CANAL, 'root_canal'),
             (OTHER, 'Other'),
    ]
    aid = models.UUIDField(primary_key=True, max_length=10, default=uuid.uuid4, editable =False)
    email = models.EmailField(blank =False, null = False, max_length=100)
    first_name = models.CharField(blank =False, null = False, max_length= 70)
    last_name = models.CharField(blank =False, null = False, max_length=70)
    phone_number = models.CharField(blank =False, null = False, max_length=15)
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    service_type = models.CharField(max_length=50, choices = SERVICE_TYPE, default = GENERAL_CHECKUP, blank=False, null=False)
    additional_notes = models.TextField()
    


    

    