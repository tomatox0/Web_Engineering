## Why

The "Book Ticket" navigation link returns a 404 Not Found error. The link points to `/book/` but no URL pattern, view, template, or supporting backend code exists to handle this route. Users cannot access the booking flow.

## What Changes

- Add `/book/` URL pattern to `apps/movies/urls.py`
- Create `book()` view function in `apps/movies/views.py` to render the booking calendar page
- Create `availability()` API view to serve seat availability data as JSON
- Create `book.html` template with movie selector dropdown and interactive calendar grid
- Create `booking.js` for client-side calendar rendering, month navigation, and availability fetching
- Add `max_seats` field to `Showtime` model for seat capacity enforcement
- Enhance `ReservationForm` with overbooking and duplicate reservation validation
- Add calendar-related CSS styles to `style.css`
- Add "Book Ticket" nav link to all existing templates

## Capabilities

### New Capabilities

- `booking`: Calendar-based booking page with movie selection, interactive date grid, and seat availability display

### Modified Capabilities

- `movie-views`: Adding `/book/` and `/api/availability/` URL patterns and corresponding view functions
- `movie-booking`: Implementing the already-specified booking requirements (calendar page, availability API, seat capacity enforcement, duplicate prevention)

## Impact

- `apps/movies/models.py` — Showtime model gains `max_seats` field
- `apps/movies/views.py` — Two new view functions (`book`, `availability`), updated `reserve` view with atomic transactions
- `apps/movies/urls.py` — Three new URL patterns (`/book/`, `/api/availability/`, `/reservation/<id>/`)
- `apps/movies/forms.py` — Enhanced `ReservationForm` with capacity and duplicate checks
- `apps/movies/templates/movies/book.html` — New template (calendar booking page)
- `apps/movies/static/movies/booking.js` — New JavaScript file (calendar logic)
- `apps/movies/migrations/0002_add_showtime_max_seats.py` — New migration
- All existing templates — Updated nav bar with "Book Ticket" link
