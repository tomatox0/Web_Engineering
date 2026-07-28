## MODIFIED Requirements

### Requirement: Seat capacity enforcement

The system SHALL enforce a maximum seat capacity per showtime. The `Showtime` model SHALL have a `max_seats` field. The total seats reserved for a showtime SHALL NOT exceed `max_seats`. Additionally, the system SHALL support reservations using the new `Reservation` model with `user`, `movie`, and `date` fields.

#### Scenario: Booking within capacity

- **WHEN** a user submits a reservation for a showtime where current total reserved seats + requested seats <= max_seats
- **THEN** the system creates the reservation successfully

#### Scenario: Booking would exceed capacity

- **WHEN** a user submits a reservation for a showtime where current total reserved seats + requested seats > max_seats
- **THEN** the system returns the booking form with a validation error indicating insufficient seats

#### Scenario: Reservation with movie and date

- **WHEN** a user submits a reservation with a movie and date using the new Reservation model
- **THEN** the system creates a Reservation record linked to the movie and date

### Requirement: One reservation per user per showtime

The system SHALL prevent a user from creating more than one confirmed reservation for the same showtime. The system SHALL also prevent a user from creating more than one confirmed reservation for the same movie and date using the new Reservation model.

#### Scenario: Duplicate reservation blocked

- **WHEN** a user submits a reservation for a showtime where they already have a confirmed reservation
- **THEN** the system returns the booking form with a validation error indicating they already have a reservation for this showtime

#### Scenario: Duplicate movie-date reservation blocked

- **WHEN** a user submits a reservation with a movie and date where they already have a confirmed reservation
- **THEN** the system returns a validation error

#### Scenario: New reservation after cancellation

- **WHEN** a user's previous reservation for a showtime has status "cancelled" and they submit a new reservation
- **THEN** the system creates the new reservation successfully
