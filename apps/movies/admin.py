from django.contrib import admin
from .models import Movie, Reservation, Showtime, User

admin.site.register(User)
admin.site.register(Movie)
admin.site.register(Showtime)
admin.site.register(Reservation)
