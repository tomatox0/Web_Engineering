## Context

The movies app already has a `Reservation` model with `user`, `showtime` (FK), `seats`, and `status` fields, plus a `book` view that renders a calendar page and a `reserve` view for seat selection. The user wants a simpler Reservation model with `user`, `movie`, and `date` fields, a `book/` URL, a booking view, and a calendar UI template.

The existing implementation uses function-based views, `@login_required` decorators, and vanilla JS for calendar interactivity. There are no services.py or selectors.py files—business logic lives in views.py and forms.py.

## Goals / Non-Goals

**Goals:**
- Add a `Reservation` model with `user`, `movie` (FK), and `date` fields
- Add a `book/` URL route pointing to a new booking view
- Create a view function that handles reservation creation (GET renders form, POST creates reservation)
- Create a `book.html` template with a calendar UI for date selection
- Follow existing patterns: function-based views, `@login_required`, Django ORM

**Non-Goals:**
- Changing the existing Reservation model or reserve view (keep backward compatibility)
- Adding services.py or selectors.py (out of scope for this change)
- Modifying the availability API or calendar JS (existing booking.js handles that)
- Adding DRF serializers or API endpoints

## Decisions

### 1. Keep existing Reservation model, add new fields
**Decision**: Add `movie` (FK to Movie) and `date` (DateField) fields to the existing Reservation model rather than creating a separate model.
**Rationale**: Avoids model duplication and migration conflicts. The existing `showtime` FK can coexist with the new fields.
**Alternative considered**: Create a new `MovieReservation` model — rejected because it fragments the reservation concept.

### 2. Function-based view with @login_required
**Decision**: Create a function-based `book_reservation` view decorated with `@login_required`.
**Rationale**: Matches existing pattern used by `reserve` and `book` views in the codebase.
**Alternative considered**: Class-based view — rejected to maintain consistency.

### 3. Simple calendar widget in template
**Decision**: Use a basic month-grid calendar in the template with date cells clickable for reservation.
**Rationale**: Keeps the template self-contained without complex JS dependencies. The existing `booking.js` can be reused or adapted.
**Alternative considered**: Full interactive calendar with AJAX — adds complexity beyond current scope.

## Risks / Trade-offs

- **[Risk]** Adding fields to existing Reservation model may require data migration for existing rows → **Mitigation**: Use nullable fields with defaults; existing reservations won't be affected.
- **[Risk]** Duplicate reservation logic (user + movie + date) needs validation → **Mitigation**: Add unique_together constraint or clean() validation.
- **[Risk]** Template calendar may not match existing booking.js style → **Mitigation**: Reuse CSS classes from existing `style.css` for visual consistency.
