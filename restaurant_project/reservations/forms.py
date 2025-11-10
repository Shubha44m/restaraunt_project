from django import forms
from .models import Reservation, Table

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['reservation_date', 'reservation_time', 'number_of_guests', 'special_requests']
        widgets = {
            'reservation_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'reservation_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'special_requests': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ✅ Replace the field dynamically with a proper ChoiceField
        self.fields['number_of_guests'] = forms.TypedChoiceField(
            choices=[(i, str(i)) for i in range(1, 9)],  # 1 to 8 guests
            coerce=int,  # ensures the selected value is saved as an integer
            widget=forms.Select(attrs={'class': 'form-select'})
        )
