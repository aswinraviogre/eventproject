from django import forms
from .models import Booking
class BookingForm(forms.ModelForm):
    booking_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        label='Event Date',
        required=True
    )
    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'event', 'booking_date']