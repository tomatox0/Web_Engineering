## Context

The movie booking app has a "Book Ticket" nav link pointing to `/book/`, but no backend handles this route. The app uses a single `apps/movies/` app with Django templates (no DRF, no template inheritance). Models include `User` (custom, email-based), `Movie`, `Showtime`, and `Reservation`. The existing reservation flow at `/reserve/<id>/` works but requires users to know a specific showtime ID — there's no discovery interface.

## Goals / Non-Goals

**Goals:**
- Implement `/book/` page with movie selector and interactive calendar showing available dates
- Add `/api/availability/` JSON endpoint for calendar data
- Enforce seat capacity per showtime via `max_seats` field on `Showtime`
- Prevent duplicate reservations per user per showtime
- Maintain atomic seat reservations to prevent overbooking under concurrency

**Non-Goals:**
- Payment processing
- Reservation cancellation or modification UI
- Email confirmations
- Template inheritance refactor (out of scope)
- Admin interface for managing movies/showtimes

## Decisions

### 1. Calendar rendering: client-side JavaScript
**Decision**: Use vanilla JavaScript (`booking.js`) to render the calendar and fetch availability via AJAX.

**Rationale**: No JS framework is used elsewhere in the project. Vanilla JS keeps the dependency footprint at zero. The calendar is simple enough (month grid + availability badges) that a framework would add complexity without benefit.

**Alternatives considered**:
- Django template-rendered calendar: Rejected because it would require full page reloads on month navigation and movie selection, breaking the interactive requirement.
- HTMX: Would require adding a new dependency and isn't used in the project.

### 2. Availability endpoint: plain JsonResponse view
**Decision**: Implement `/api/availability/` as a standard Django view returning `JsonResponse`, not a DRF endpoint.

**Rationale**: The project has no DRF dependency. The endpoint is simple (query showtimes, aggregate by date, return JSON). Adding DRF for one endpoint would be over-engineering.

**Alternatives considered**:
- DRF serializer + APIView: Rejected due to unnecessary dependency.
- Template fragment with HTMX: Rejected (no HTMX in project).

### 3. Seat capacity: new `max_seats` field on Showtime
**Decision**: Add a `PositiveIntegerField(default=100)` to `Showtime` rather than a separate capacity table.

**Rationale**: Capacity is per-showtime and doesn't change. A single field is the simplest approach. Default of 100 is reasonable for a cinema context.

**Alternatives considered**:
- Separate `SeatMap` model: Over-engineered for this use case.
- No capacity limit: Violates the booking requirements.

### 4. Concurrency safety: `select_for_update()` with `transaction.atomic()`
**Decision**: Wrap reservation creation in `transaction.atomic()` with `select_for_update()` on the showtime row.

**Rationale**: Multiple users could book the same showtime simultaneously. Without row-level locking, two concurrent requests could both read available seats as sufficient, then both insert reservations exceeding capacity.

**Alternatives considered**:
- Optimistic locking with version field: More complex, requires retry logic.
- Database-level CHECK constraint: Can prevent overbooking but doesn't give user-friendly error messages.

### 5. Duplicate prevention: application-level check in form validation
**Decision**: Check for existing confirmed reservation in `ReservationForm.clean()` before saving.

**Rationale**: Simple query check. The `atomic` transaction ensures no race condition between the check and the insert.

## Risks / Trade-offs

- **Race condition window**: Even with `select_for_update()`, there's a brief window between the availability check in the calendar and the actual reservation. A user could see available seats, click, and find them gone. → Mitigation: Show clear error message; user can pick another date.
- **No transaction retry**: If the `select_for_update()` lock times out, the user gets an error. → Mitigation: Acceptable for this scale; could add retry logic later.
- **Calendar state staleness**: Availability data fetched via AJAX may become stale between fetch and click. → Mitigation: The reservation form re-validates capacity atomically.
