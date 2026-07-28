## 1. Model Changes

- [x] 1.1 Add `movie` (ForeignKey to Movie, CASCADE) and `date` (DateField) fields to the existing Reservation model in `apps/movies/models.py`
- [x] 1.2 Add `unique_together` constraint on (`user`, `movie`, `date`) to prevent duplicate reservations
- [x] 1.3 Create and apply database migration for the new fields

## 2. URL Configuration

- [x] 2.1 Add URL route `path("book/", views.book_reservation, name="book-reservation")` in `apps/movies/urls.py`

## 3. View Implementation

- [x] 3.1 Create `book_reservation` function in `apps/movies/views.py` with `@login_required` decorator
- [x] 3.2 Implement GET handler: fetch all movies, render `movies/book_reservation.html` with movie list and calendar context
- [x] 3.3 Implement POST handler: validate form data (user, movie, date), check for duplicate reservation, create Reservation record, redirect to confirmation page
- [x] 3.4 Add validation logic to prevent duplicate confirmed reservations per user/movie/date

## 4. Template Creation

- [x] 4.1 Create `apps/movies/templates/movies/book_reservation.html` with calendar UI
- [x] 4.2 Add movie selector dropdown to the template
- [x] 4.3 Add month navigation (previous/next) controls to the calendar
- [x] 4.4 Add reservation form with hidden fields for user and movie, visible date picker
- [x] 4.5 Style calendar using existing CSS classes from `style.css`

## 5. Form Handling

- [x] 5.1 Create a simple reservation form or handle form data directly in the view
- [x] 5.2 Add validation for: required fields, date not in the past, movie exists
- [x] 5.3 Add duplicate reservation check with user-friendly error message

## 6. Verification

- [x] 6.1 Run `python manage.py makemigrations` to verify migration generation
- [x] 6.2 Run `python manage.py migrate` to apply migration
- [x] 6.3 Verify the booking page renders at `/book/` for authenticated users
- [x] 6.4 Verify unauthenticated users are redirected to login
