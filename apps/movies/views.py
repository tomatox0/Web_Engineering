from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LoginForm, RegistrationForm, ReservationForm, SearchForm
from .models import Movie, Reservation, Showtime, User


def home(request):
    return render(request, "movies/home.html")


def movie_list(request):
    movies = Movie.objects.all()
    return render(request, "movies/list.html", {"movies": movies})


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegistrationForm()
    return render(request, "movies/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.user
            login(request, user)
            return redirect("home")
    else:
        form = LoginForm()
    return render(request, "movies/login.html", {"form": form})


@login_required
def reserve(request, showtime_id):
    showtime = get_object_or_404(Showtime, pk=showtime_id)
    if request.method == "POST":
        form = ReservationForm(
            request.POST, showtime=showtime, user=request.user
        )
        if form.is_valid():
            with transaction.atomic():
                locked_showtime = Showtime.objects.select_for_update().get(
                    pk=showtime.pk
                )
                reservation = Reservation.objects.create(
                    user=request.user,
                    showtime=locked_showtime,
                    seats=form.cleaned_data["seats"],
                    status=Reservation.Status.CONFIRMED,
                )
            return redirect("reservation-confirmation", reservation_id=reservation.pk)
    else:
        form = ReservationForm(showtime=showtime, user=request.user)
    return render(
        request,
        "movies/reserve.html",
        {"form": form, "showtime": showtime},
    )


def movie_search(request):
    form = SearchForm(request.GET)
    results = []
    if form.is_valid() and form.cleaned_data["q"]:
        q = form.cleaned_data["q"]
        results = Movie.objects.filter(
            title__icontains=q
        ) | Movie.objects.filter(description__icontains=q)
    return render(
        request, "movies/search.html", {"form": form, "results": results}
    )


def reservation_confirmation(request, reservation_id):
    reservation = get_object_or_404(Reservation, pk=reservation_id)
    return render(request, "movies/confirmation.html", {"reservation": reservation})


def availability(request):
    movie_id = request.GET.get("movie_id")
    if not movie_id:
        return JsonResponse({"error": "movie_id is required"}, status=400)

    movie = get_object_or_404(Movie, pk=movie_id)

    showtimes = Showtime.objects.filter(movie=movie)
    date_availability = {}

    for showtime in showtimes:
        date_key = showtime.start_time.date().isoformat()
        reserved = (
            Reservation.objects.filter(
                showtime=showtime,
                status=Reservation.Status.CONFIRMED,
            ).aggregate(total=Sum("seats"))["total"]
            or 0
        )
        available = showtime.max_seats - reserved

        if date_key not in date_availability:
            date_availability[date_key] = {
                "date": date_key,
                "available_seats": 0,
                "showtimes": [],
            }

        date_availability[date_key]["available_seats"] += available
        date_availability[date_key]["showtimes"].append({
            "id": showtime.pk,
            "time": showtime.start_time.strftime("%H:%M"),
            "available_seats": available,
            "price": str(showtime.price),
        })

    return JsonResponse(list(date_availability.values()), safe=False)


@login_required
def book(request):
    movies = Movie.objects.all()
    return render(request, "movies/book.html", {"movies": movies})


@login_required
def book_reservation(request):
    movies = Movie.objects.all()
    error = None

    if request.method == "POST":
        movie_id = request.POST.get("movie")
        date_str = request.POST.get("date")
        showtime_id = request.POST.get("showtime_id")

        if not movie_id or not date_str or not showtime_id:
            error = "Please select a movie, date, and showtime."
        else:
            try:
                movie = Movie.objects.get(pk=movie_id)
                showtime = Showtime.objects.get(pk=showtime_id)
            except (Movie.DoesNotExist, Showtime.DoesNotExist):
                error = "Invalid movie or showtime selected."
            else:
                from datetime import date as date_cls
                try:
                    res_date = date_cls.fromisoformat(date_str)
                except ValueError:
                    error = "Invalid date format."
                else:
                    if res_date < date_cls.today():
                        error = "Cannot reservation for a past date."
                    else:
                        # 💡 修正箇所1: チェックの対象を movie と date ではなく、showtime に変更
                        existing = Reservation.objects.filter(
                            user=request.user,
                            showtime=showtime,
                            status=Reservation.Status.CONFIRMED,
                        ).exists()
                        
                        if existing:
                            error = "You already have a reservation for this showtime."
                        else:
                            # 💡 修正箇所2: エラーの真犯人！保存するデータを正しい形に修正し、seats=1 を追加
                            reservation = Reservation.objects.create(
                                user=request.user,
                                showtime=showtime,
                                seats=1,  # 予約する座席数を1席として指定
                                status=Reservation.Status.CONFIRMED,
                            )
                            return redirect("reservation-confirmation", reservation_id=reservation.pk)

    return render(request, "movies/book_reservation.html", {
        "movies": movies,
        "error": error,
    })
