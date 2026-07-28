## Context

The project has two booking flows that both use a calendar widget:
1. **Book Ticket** (`/book/`) — fetches per-date seat availability from `/api/availability/` via `booking.js`, then redirects to a reserve page
2. **Make a Reservation** (`/book-reservation/`) — simpler date-only picker with inline JS, submits a form to create a reservation

Both pages share a similar calendar skeleton (7-column grid with day headers) and CSS styles (lines 245–359 in `style.css`). The current implementation is functional but visually rough: date cells lack consistent sizing, unavailable dates are only partially styled, and the Reserve button logic is basic.

No backend changes are needed — this is purely a frontend CSS/HTML/JS improvement.

## Goals / Non-Goals

**Goals:**
- Redesign the calendar grid to match a standard date-picker appearance (square date cells, clean borders, consistent spacing)
- Add month/year header with prev/next navigation that works on both pages
- Visually gray out and disable past dates and weekends
- Activate the Reserve button only when a valid (available, non-past, non-weekend) date is selected
- Ensure the calendar works responsively on mobile and desktop
- Keep both booking flows (book.html and book_reservation.html) visually consistent

**Non-Goals:**
- No changes to the availability API or backend views
- No changes to the Reservation model or booking logic
- No new external JavaScript libraries or CSS frameworks
- No changes to the reserve page (`reserve.html`) or confirmation page

## Decisions

### Decision 1: Shared CSS classes, separate JS implementations
**Choice**: Keep the calendar CSS unified in `style.css` but maintain separate JS files (inline for `book_reservation.html`, external `booking.js` for `book.html`).

**Rationale**: The two pages have different data requirements — `book.html` fetches availability per movie, while `book_reservation.html` is a simple date picker. Merging them would require conditional logic that adds complexity without benefit. The CSS can be shared since the visual grid structure is identical.

**Alternative considered**: Single JS module with configuration — rejected because the booking.js already handles API integration and redirect logic that doesn't apply to book_reservation.

### Decision 2: CSS Grid for calendar layout
**Choice**: Use CSS Grid with `grid-template-columns: repeat(7, 1fr)` for the calendar body, keeping the existing grid approach but tightening cell sizing.

**Rationale**: CSS Grid is well-supported, naturally handles the 7-column layout, and the project already uses it. Square cells achieved via `aspect-ratio: 1` or fixed `min-height`.

**Alternative considered**: HTML `<table>` — rejected because CSS Grid provides better control over styling and responsiveness.

### Decision 3: Weekend dates disabled by default
**Choice**: Disable Saturday and Sunday dates in the calendar rendering logic (JS), not in the backend.

**Rationale**: Weekend unavailability is a UI concern — the backend doesn't enforce it, and the user request specifically mentions graying out weekends. The JS will check `getDay()` and apply the disabled class.

### Decision 4: Reserve button state managed by JS
**Choice**: The Reserve button starts `disabled` and is enabled via JS only when a user clicks an available (non-past, non-weekend) date. Deselecting or navigating months resets it.

**Rationale**: This is already the pattern in `book_reservation.html`. The change is to make the visual styling more prominent (larger button, clearer disabled state) and ensure the same logic applies to `book.html`'s flow.

## Risks / Trade-offs

- **[Risk]** Two separate JS implementations could drift visually → **Mitigation**: Extract shared calendar rendering into a common pattern; rely on shared CSS classes for visual consistency.
- **[Risk]** Disabling weekends may confuse users who expect weekend showtimes → **Mitigation**: If the business later adds weekend showtimes, the JS logic can be toggled; for now, match the user's request.
- **[Risk]** `aspect-ratio` CSS property not supported in older browsers → **Mitigation**: Use `min-height` with `padding-bottom` as fallback; current project targets modern browsers.
