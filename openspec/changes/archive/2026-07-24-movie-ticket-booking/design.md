## Context

The Django movies app currently has a basic reservation flow: users browse movies, click into a showtime, and submit a seat count form. This works but offers no calendar view, no capacity awareness, and no protection against overbooking or double-booking.

The project uses a single `apps.movies` app with function-based views, manual HTML form rendering, no template inheritance, and a custom email-based User model. There is no JavaScript in the project today. All templates are standalone HTML documents with duplicated header/footer.

The `Showtime` model links a `Movie` to a `start_time` (DateTimeField) and `price`. The `Reservation` model links a `User` to a `Showtime` with a `seats` count and `status`.

## Goals / Non-Goals

**Goals:**
- Let users pick a movie, then see a calendar showing which dates have showtimes and how many seats remain
- Prevent overbooking by enforcing a max capacity per showtime
- Prevent a user from booking the same showtime twice
- Disable past dates and fully booked dates in the calendar UI
- Prevent double-submission of the reserve button via JavaScript
- Dynamically update calendar availability when a movie is selected (no page reload)
- Add "Book Ticket" nav link to all pages

**Non-Goals:**
- Individual seat selection (seat map) — users book a count of seats, not specific seats
- Payment processing
- User-facing reservation management (cancel/modify existing reservations)
- Class-based views or DRF — staying with function-based views and vanilla JS
- Template inheritance refactor — nav link will be added to each template individually
- Logout or "My Reservations" pages — out of scope for this change

## Decisions

### 1. Add `max_seats` field to `Showtime` instead of a separate `ScreeningCapacity` model

**Choice**: Add a `PositiveIntegerField` directly on `Showtime`.

**Why**: A showtime already represents a single screening at a specific time. Capacity is an intrinsic property of that screening. A separate model adds a join for no benefit since there's a 1:1 relationship.

**Alternatives considered**:
- `ScreeningCapacity` foreign key model — rejected as over-engineered for 1:1 relationship
- Capacity on `Movie` — rejected because different showtimes of the same movie can have different room sizes

### 2. New `/book/` page as the primary booking entry point

**Choice**: Create a dedicated `/book/` URL with a new `book` view and `book.html` template, rather than modifying the existing `/reserve/<showtime_id>/` flow.

**Why**: The existing reserve flow is showtime-centric (you already know which showtime). The new flow is movie-centric (pick a movie, then browse dates on a calendar). These are fundamentally different UX flows. Keeping both allows the old flow to still work for direct links while the new calendar flow provides the improved experience.

**Alternatives considered**:
- Replace `/reserve/` entirely — rejected because existing links and the confirmation spec depend on it
- Add calendar to movie list page — rejected because it conflates browsing and booking

### 3. JSON availability endpoint instead of embedding data in HTML

**Choice**: Create `/api/availability/?movie_id=<id>` returning JSON with date-level seat availability. The calendar JS fetches this on movie selection.

**Why**: Enables dynamic updates without page reload. Keeps the view layer clean. The endpoint is simple (one query per movie) and avoids template-based data embedding.

**Alternatives considered**:
- Embed availability data as `data-*` attributes in initial HTML — rejected because it requires a page reload when movie changes
- Django template `{% include %}` with AJAX partial rendering — rejected as more complex than a clean JSON endpoint

### 4. Server-side validation in the form, not just the view

**Choice**: Add overbooking and duplicate-check validation to `ReservationForm.clean()` so it runs on both the `/book/` and `/reserve/` flows.

**Why**: Centralizes validation logic. Both booking paths benefit from the same rules. Form validation is the natural Django pattern.

**Alternatives considered**:
- View-level validation only — rejected because it would need duplication across two views
- Model-level validation in `full_clean()` — considered but form-level is more conventional for user-facing validation

### 5. Vanilla JavaScript with no framework

**Choice**: Write `booking.js` using vanilla DOM manipulation, `fetch` API, and CSS class toggling.

**Why**: The project has no JS tooling, no build step, and no npm. Adding React/Vue for one page is disproportionate. The calendar logic is straightforward (render a month grid, toggle classes on dates).

**Alternatives considered**:
- FullCalendar.js library — rejected to avoid external dependency and keep the project self-contained
- HTMX — rejected because the project doesn't use it and it would add a dependency for one feature

### 6. Update nav in all templates individually

**Choice**: Add the "Book Ticket" `<a>` tag to the `<nav>` in each of the 7 existing templates plus the new `book.html`.

**Why**: The project has no base template. Introducing template inheritance is a separate refactor. For now, matching the existing pattern (duplication) is consistent and low-risk.

**Alternatives considered**:
- Create `base.html` with `{% block %}` — rejected as a scope expansion; can be done as a follow-up change

## Risks / Trade-offs

- **Race condition on overbooking** → Two users could book the last seat simultaneously. Mitigation: Use `select_for_update()` in the booking transaction to lock the Showtime row. This is sufficient for SQLite (dev) and works with PostgreSQL (production).
- **Nav link duplication** → Adding "Book Ticket" to 8 templates means 8 edits for any future nav change. Mitigation: Accept for now; template inheritance refactor is a natural follow-up.
- **No logout in scope** → Users can log in but not log out from the UI. Mitigation: Out of scope; noted as a known gap.
- **Calendar month navigation** → Only showing the current month may hide showtimes in adjacent months. Mitigation: The calendar will show the current month by default; users can navigate forward/back with month arrows.
