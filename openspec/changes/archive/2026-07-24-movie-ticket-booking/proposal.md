## Why

The current reservation system requires users to navigate to a specific showtime page to book tickets, with no way to browse available dates or see capacity. Users also have no protection against double-booking the same date, and the system allows overbooking past venue capacity. A calendar-based booking UI with real-time availability and backend validation will make the booking experience intuitive and reliable.

## What Changes

- Add a `max_seats` field to the `Showtime` model to enforce per-screening capacity limits
- Create a new calendar-based booking page where users select a movie, then see an interactive calendar with available dates
- Implement backend API endpoints to serve date availability data (seats remaining per date) and to validate bookings
- Add server-side validation to prevent overbooking (reject reservations when `max_seats` is reached) and enforce one reservation per user per showtime
- Add client-side JavaScript to: disable past dates and fully booked dates in the calendar, prevent double-submission of the reserve button, and dynamically update calendar availability when a movie is selected
- Add a "Book Ticket" link to the navigation bar across all templates

## Capabilities

### New Capabilities

- `movie-booking`: Calendar-based movie ticket booking with interactive date selection, real-time availability display, overbooking prevention, and double-submission protection

### Modified Capabilities

- `movie-views`: The existing reservation view and URL scheme will be extended with a new booking page (`/book/`), AJAX availability endpoint, and enhanced validation logic

## Impact

- **Models**: `apps/movies/models.py` — `Showtime` model gains `max_seats` field (new migration required)
- **Views**: `apps/movies/views.py` — new `book` view and `availability` JSON endpoint
- **URLs**: `apps/movies/urls.py` — new `/book/` and `/api/availability/` patterns
- **Forms**: `apps/movies/forms.py` — enhanced `ReservationForm` with overbooking and duplicate checks
- **Templates**: `apps/movies/templates/movies/` — new `book.html` template; all 7 existing templates updated with "Book Ticket" nav link
- **Static assets**: `apps/movies/static/movies/` — new `booking.js` for calendar interactivity; `style.css` updated for calendar styles
- **Dependencies**: No new external dependencies; uses vanilla JavaScript and Django's built-in capabilities
