# Reservation Model

Data model for storing user movie reservations with status tracking.

## Requirements

### Requirement: Reservation model with user, movie, and date fields

The system SHALL provide a `Reservation` model that stores user movie reservations with the following fields:
- `user`: ForeignKey to the User model (CASCADE)
- `movie`: ForeignKey to the Movie model (CASCADE)
- `date`: DateField for the reservation date
- `status`: CharField with choices "confirmed" / "cancelled" (default: "confirmed")
- `created_at`: DateTimeField (auto_now_add)

#### Scenario: Create a reservation

- **WHEN** a user submits a valid reservation with user, movie, and date
- **THEN** the system creates a Reservation record with status "confirmed"

#### Scenario: Prevent duplicate reservation per user per movie per date

- **WHEN** a user submits a reservation for a movie and date where they already have a confirmed reservation
- **THEN** the system rejects the reservation with a validation error

#### Scenario: Allow new reservation after cancellation

- **WHEN** a user has a cancelled reservation for a movie and date and submits a new reservation for the same movie and date
- **THEN** the system creates the new reservation successfully
