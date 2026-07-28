## 1. Model Changes

- [x] 1.1 Add `max_seats` field to `Showtime` model in `apps/movies/models.py` (PositiveIntegerField, default=100)
- [x] 1.2 Create and run migration for `max_seats` field

## 2. Form Enhancements

- [x] 2.1 Add overbooking validation to `ReservationForm.clean()` — check total reserved seats + requested seats <= max_seats
- [x] 2.2 Add duplicate reservation validation to `ReservationForm.clean()` — block if user has existing confirmed reservation for showtime

## 3. View Implementation

- [x] 3.1 Add `book()` view function in `apps/movies/views.py` — GET only, `@login_required`, renders `movies/book.html` with movie list
- [x] 3.2 Add `availability()` API view in `apps/movies/views.py` — accepts `movie_id` query param, returns JSON with dates and available seats
- [x] 3.3 Update `reserve()` view to use `transaction.atomic()` with `select_for_update()` on showtime row

## 4. URL Configuration

- [x] 4.1 Add `/book/` URL pattern mapping to `views.book` with name `book`
- [x] 4.2 Add `/api/availability/` URL pattern mapping to `views.availability` with name `availability`

## 5. Template Creation

- [x] 5.1 Create `apps/movies/templates/movies/book.html` with movie selector dropdown and calendar grid container
- [x] 5.2 Add "Book Ticket" nav link to all 7 existing templates (`home.html`, `list.html`, `search.html`, `login.html`, `register.html`, `reserve.html`, `confirmation.html`)

## 6. Static Assets

- [x] 6.1 Create `apps/movies/static/movies/booking.js` — calendar rendering, month navigation, availability fetching, date click handling
- [x] 6.2 Add calendar grid CSS styles to `apps/movies/static/movies/css/style.css`

## 7. Verification

- [x] 7.1 Run `python manage.py migrate` to apply migration
- [x] 7.2 Run `python manage.py runserver` and verify `/book/` loads without 404
- [x] 7.3 Test booking flow: select movie → view calendar → click date → reserve seats → confirmation
- [x] 7.4 Test edge cases: overbooking prevention, duplicate reservation block, unauthenticated redirect
