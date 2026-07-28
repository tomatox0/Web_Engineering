# Booking

Browser-accessible booking page for customers to select movies, browse available dates on a calendar, and reserve seats.

## Requirements

### Requirement: Calendar booking page
The system SHALL provide a booking page at `/book/` that displays a movie selector dropdown and an interactive calendar grid showing available showtime dates for the selected movie. The page SHALL also support creating reservations with user, movie, and date fields.

#### Scenario: Booking page renders
- **WHEN** an authenticated user navigates to `/book/` via GET
- **THEN** the system returns HTTP 200 and renders `movies/book.html` containing a movie selector dropdown and a calendar grid for the current month

#### Scenario: Unauthenticated user accesses booking page
- **WHEN** an unauthenticated user navigates to `/book/`
- **THEN** the system redirects to `/login/` with a `next` parameter pointing to `/book/`

#### Scenario: Booking page with reservation form
- **WHEN** an authenticated user navigates to `/book/` via GET
- **THEN** the system renders a form that allows selecting a movie and date to create a reservation

### Requirement: Movie selector drives calendar
The system SHALL update the calendar dynamically when a user selects a different movie from the dropdown, without reloading the page.

#### Scenario: Movie selection triggers calendar update
- **WHEN** a user selects a movie from the dropdown
- **THEN** the system fetches availability data via `/api/availability/?movie_id=<id>` and updates the calendar grid to show dates with available showtimes for that movie

#### Scenario: No movie selected
- **WHEN** the booking page loads with no movie pre-selected
- **THEN** the calendar displays the current month with all dates grayed out and a prompt to select a movie

### Requirement: Date availability display
The system SHALL visually distinguish calendar dates based on availability using a classic date-picker style: available dates (showtimes with remaining seats) SHALL be clickable square cells with a hover highlight, past dates SHALL be disabled with reduced opacity, weekend dates (Saturday and Sunday) SHALL be disabled and grayed out, and fully booked dates SHALL be visually disabled with a distinct tinted background and non-clickable.

#### Scenario: Available date displayed
- **WHEN** a date has one or more showtimes with remaining seats for the selected movie
- **THEN** the calendar renders that date as a bordered square cell with centered day number, a hover highlight effect, and a visual indicator of available seats

#### Scenario: Past date disabled
- **WHEN** a date is before today
- **THEN** the calendar renders that date as a grayed-out square cell with reduced opacity and it is not clickable

#### Scenario: Fully booked date grayed out
- **WHEN** all showtimes for a date have zero remaining seats
- **THEN** the calendar renders that date as a disabled square cell with a distinct tinted background (e.g., light red) and it is not clickable

#### Scenario: Weekend date disabled
- **WHEN** a date falls on a Saturday or Sunday
- **THEN** the calendar renders that date as a grayed-out square cell with reduced opacity and it is not clickable

#### Scenario: No showtimes for date
- **WHEN** a date has no showtimes for the selected movie
- **THEN** the calendar renders that date as available but without a seat count indicator

### Requirement: Availability API endpoint
The system SHALL provide a JSON endpoint at `/api/availability/` that accepts a `movie_id` query parameter and returns a list of dates with their available seat counts for the selected movie.

#### Scenario: Availability data returned
- **WHEN** a GET request is made to `/api/availability/?movie_id=1`
- **THEN** the system returns HTTP 200 with JSON containing an array of objects, each with a `date` (ISO format) and `available_seats` (integer) field

#### Scenario: Invalid movie ID
- **WHEN** a GET request is made to `/api/availability/?movie_id=999` and no Movie with id=999 exists
- **THEN** the system returns HTTP 404

#### Scenario: Movie with no showtimes
- **WHEN** a GET request is made to `/api/availability/?movie_id=1` and the movie has no showtimes
- **THEN** the system returns HTTP 200 with an empty array

### Requirement: Seat capacity enforcement
The system SHALL enforce a maximum seat capacity per showtime. The `Showtime` model SHALL have a `max_seats` field. The total seats reserved for a showtime SHALL NOT exceed `max_seats`.

#### Scenario: Booking within capacity
- **WHEN** a user submits a reservation for a showtime where current total reserved seats + requested seats <= max_seats
- **THEN** the system creates the reservation successfully

#### Scenario: Booking would exceed capacity
- **WHEN** a user submits a reservation for a showtime where current total reserved seats + requested seats > max_seats
- **THEN** the system returns the booking form with a validation error indicating insufficient seats

### Requirement: One reservation per user per showtime
The system SHALL prevent a user from creating more than one confirmed reservation for the same showtime.

#### Scenario: Duplicate reservation blocked
- **WHEN** a user submits a reservation for a showtime where they already have a confirmed reservation
- **THEN** the system returns the booking form with a validation error indicating they already have a reservation for this showtime

#### Scenario: New reservation after cancellation
- **WHEN** a user's previous reservation for a showtime has status "cancelled" and they submit a new reservation
- **THEN** the system creates the new reservation successfully

### Requirement: Double-submission prevention
The system SHALL prevent double-submission of the reservation form by disabling the submit button after the first click.

#### Scenario: Button disabled after click
- **WHEN** a user clicks the "Reserve" button on the booking form
- **THEN** the button becomes inactive (disabled) and the form submits; the button does not become re-enabled even if the submission fails

### Requirement: Calendar month navigation
The system SHALL allow users to navigate between months in the calendar using previous/next arrow controls. The calendar header SHALL display the month and year (e.g., "July 2026"). Navigating months SHALL reset any selected date and disable the Reserve button.

#### Scenario: Navigate to next month
- **WHEN** a user clicks the next month arrow
- **THEN** the calendar header updates to show the next month and year, the grid re-renders, and availability data is refreshed for that month

#### Scenario: Navigate to previous month
- **WHEN** a user clicks the previous month arrow
- **THEN** the calendar header updates to show the previous month and year, the grid re-renders, and availability data is refreshed for that month

#### Scenario: Previous month arrow disabled on current month
- **WHEN** the calendar is showing the current month
- **THEN** the previous month arrow is visually disabled (grayed out, cursor not-allowed) and does not respond to clicks

#### Scenario: Month navigation resets selection
- **WHEN** a user navigates to a different month while a date is selected
- **THEN** the selected date is cleared, the Reserve button returns to disabled state, and the calendar prompt text resets

### Requirement: Booking page navigation link
The system SHALL display a "Book Ticket" link in the navigation bar of all pages, including the booking page itself.

#### Scenario: Book Ticket link present
- **WHEN** any page is rendered
- **THEN** the navigation bar contains a "Book Ticket" link pointing to `/book/`
