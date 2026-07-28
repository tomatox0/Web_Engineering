## Why

The current booking calendar UI in both `book.html` and `book_reservation.html` works functionally but lacks the polish and clarity of a standard date picker. Users need a clear, recognizable calendar grid with proper month navigation, visually disabled unavailable dates, and a Reserve button that activates only on valid selection. This improves usability and reduces confusion about which dates are selectable.

## What Changes

- Redesign the calendar widget to use a clean 7-column grid with visible day-of-week headers (S, M, T, W, T, F, Sa)
- Add month/year display at the top with previous/next navigation arrows
- Style date cells as clickable squares with clear visual states: available, unavailable (grayed out / disabled), and selected
- Disable and visually gray out past dates and weekends (or other non-bookable dates)
- Add a "Reserve" button below the calendar that is disabled until a valid date is selected
- Apply CSS styling consistent with a classic date-picker appearance

## Capabilities

### New Capabilities
- `booking-calendar-ui`: Calendar widget UI/UX — visual layout, date cell styling, month navigation, and selection-driven button state for both booking pages

### Modified Capabilities
- `booking`: Calendar booking page requirements gain additional UI presentation rules (date cell visual states, Reserve button activation logic)

## Impact

- **Templates**: `apps/movies/templates/movies/book_reservation.html` and `apps/movies/templates/movies/book.html` — calendar HTML structure and inline script changes
- **CSS**: `apps/movies/static/movies/css/style.css` — calendar grid, date cell, and button styles
- **JavaScript**: Inline script in `book_reservation.html` and `apps/movies/static/movies/booking.js` — date cell rendering, unavailable-date logic, and Reserve button state management
- **No backend changes**: No model, view, or API modifications required
