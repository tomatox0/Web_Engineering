from django import forms
from django.contrib.auth import authenticate
from django.db.models import Sum

from .models import Movie, Reservation, Showtime, User


class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm password", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["email", "first_name", "last_name"]

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        email = self.cleaned_data.get("email")
        password = self.cleaned_data.get("password")
        if email and password:
            user = authenticate(email=email, password=password)
            if user is None:
                raise forms.ValidationError("Invalid email or password.")
            self.user = user
        return self.cleaned_data


class ReservationForm(forms.Form):
    seats = forms.IntegerField(min_value=1, max_value=10, label="Number of seats")

    def __init__(self, *args, showtime=None, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.showtime = showtime
        self.user = user

    def clean(self):
        cleaned_data = super().clean()
        seats = cleaned_data.get("seats")
        if not seats or not self.showtime or not self.user:
            return cleaned_data

        total_reserved = (
            Reservation.objects.filter(
                showtime=self.showtime,
                status=Reservation.Status.CONFIRMED,
            ).aggregate(total=Sum("seats"))["total"]
            or 0
        )

        if total_reserved + seats > self.showtime.max_seats:
            available = self.showtime.max_seats - total_reserved
            raise forms.ValidationError(
                f"Only {available} seat(s) available for this showtime."
            )

        if Reservation.objects.filter(
            user=self.user,
            showtime=self.showtime,
            status=Reservation.Status.CONFIRMED,
        ).exists():
            raise forms.ValidationError(
                "You already have a reservation for this showtime."
            )

        return cleaned_data


class SearchForm(forms.Form):
    q = forms.CharField(required=False, label="Search movies")
