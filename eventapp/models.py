from django.db import models

# Create your models here.
class Event(models.Model):
    img = models.ImageField(upload_to='pics')
    name = models.CharField(max_length=100)
    desc = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    booking_date = models.DateField()
    booked_on = models.DateTimeField(auto_now_add=True)