## Why

The movie booking system needs a data model to persist user reservations and the backend logic to create them. Without a `Reservation` model and booking view, users cannot actually book tickets—only browse availability.

## What Changes

- Add a `Reservation` model to `movies/models.py` with fields for user, movie, and date
- Add a URL route at `book/` in `movies/urls.py` pointing to a new booking view
- Create a view function in `movies/views.py` to handle reservation creation and render the booking template
- Create the `movies/book.html` template with a calendar UI for selecting dates

## Capabilities

### New Capabilities

- `reservation-model`: Data model for persisting user movie reservations with user, movie, and date fields

### Modified Capabilities

- `movie-booking`: Adding Reservation model requirement and booking view implementation details to the existing calendar booking page spec
- `booking`: Adding Reservation model requirement to the existing booking spec

## Impact

- `movies/models.py` — new Reservation model
- `movies/urls.py` — new URL route
- `movies/views.py` — new booking view function
- `movies/templates/movies/book.html` — new template file
- Database — new migration for Reservation table
