## MODIFIED Requirements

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
