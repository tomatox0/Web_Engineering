## 1. Model & Migration

- [x] 1.1 Add `max_seats` PositiveIntegerField (default=100) to the `Showtime` model in `apps/movies/models.py`
- [x] 1.2 Create and apply a new migration for the `max_seats` field

## 2. Backend Validation

- [x] 2.1 Update `ReservationForm` in `apps/movies/forms.py` to accept `showtime` and `user` arguments
- [x] 2.2 Add overbooking validation in `ReservationForm.clean()`: compute reserved seats for the showtime and reject if requested seats would exceed `max_seats`
- [x] 2.3 Add duplicate reservation validation in `ReservationForm.clean()`: reject if user already has a confirmed reservation for the showtime
- [x] 2.4 Update the existing `reserve` view to pass `showtime` and `user` to `ReservationForm`
- [x] 2.5 Wrap the reservation creation in `transaction.atomic()` with `select_for_update()` on the Showtime to prevent race conditions

## 3. Availability API Endpoint

- [x] 3.1 Create an `availability` view in `apps/movies/views.py` that accepts `movie_id` query param and returns JSON with per-date seat availability
- [x] 3.2 Register the `/api/availability/` URL pattern in `apps/movies/urls.py`
- [x] 3.3 Handle 404 for invalid movie_id and empty showtimes case

## 4. Booking Page View & Template

- [x] 4.1 Create a `book` view in `apps/movies/views.py` (login-required) that renders a movie selector and calendar placeholder
- [x] 4.2 Create `apps/movies/templates/movies/book.html` with movie dropdown, calendar grid container, and navigation structure matching existing templates
- [x] 4.3 Register the `/book/` URL pattern in `apps/movies/urls.py`

## 5. Calendar JavaScript

- [x] 5.1 Create `apps/movies/static/movies/booking.js` with calendar rendering logic: month grid, day headers, date cells
- [x] 5.2 Implement movie selector `change` handler that fetches `/api/availability/?movie_id=<id>` and updates calendar date cells with availability data
- [x] 5.3 Implement past date disabling: compare each date to today and add disabled class
- [x] 5.4 Implement fully booked date graying: dates with zero available seats get grayed-out class and lose click handler
- [x] 5.5 Implement month navigation arrows: previous/next month buttons that re-render the calendar and re-fetch availability
- [x] 5.6 Implement double-submission prevention: disable the Reserve button on form submit and keep it disabled
- [x] 5.7 Load `booking.js` in `book.html` via `{% static %}` tag

## 6. CSS Updates

- [x] 6.1 Add calendar grid styles to `apps/movies/static/movies/style.css` (grid layout, date cell sizing, hover states)
- [x] 6.2 Add styles for disabled dates (past), available dates, fully booked dates (grayed out), and date hover effects
- [x] 6.3 Add calendar header styles (month label, navigation arrows)
- [x] 6.4 Add seat count indicator badge styles within date cells

## 7. Navigation Bar Update

- [x] 7.1 Add "Book Ticket" link (`<a href="{% url 'book' %}">Book Ticket</a>`) to the `<nav>` in `home.html`
- [x] 7.2 Add "Book Ticket" link to `list.html`
- [x] 7.3 Add "Book Ticket" link to `search.html`
- [x] 7.4 Add "Book Ticket" link to `register.html`
- [x] 7.5 Add "Book Ticket" link to `login.html`
- [x] 7.6 Add "Book Ticket" link to `reserve.html`
- [x] 7.7 Add "Book Ticket" link to `confirmation.html`

## 8. Integration & Polish

- [x] 8.1 Ensure the booking page calendar shows a prompt to select a movie when no movie is chosen
- [x] 8.2 Ensure clicking an available date on the calendar navigates to the reserve page for the showtime on that date
- [x] 8.3 Test the full flow: select movie → see calendar → click date → reserve → confirmation page
