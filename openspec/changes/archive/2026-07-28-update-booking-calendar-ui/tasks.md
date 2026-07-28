## 1. Calendar CSS Styles

- [x] 1.1 Update `.calendar-container` styles in `style.css`: add border, border-radius, overflow hidden, and consistent padding for a contained date-picker look
- [x] 1.2 Update `.calendar-header` styles: center month/year label, style prev/next buttons with equal sizing and hover/active states
- [x] 1.3 Update `.calendar-day-header` styles: uppercase labels (S, M, T, W, T, F, Sa), font-weight 600, light background, centered text
- [x] 1.4 Update `.calendar-date` styles: enforce square cells using `aspect-ratio: 1` (with `min-height` fallback), centered day number, border, and cursor pointer
- [x] 1.5 Add `.calendar-date:hover` state: subtle background highlight for available dates
- [x] 1.6 Add `.calendar-date.selected` state: distinct background color and bold border for the currently selected date
- [x] 1.7 Update `.calendar-date-disabled` and `.calendar-date-past` styles: reduced opacity (0.4), cursor not-allowed, no hover highlight
- [x] 1.8 Add `.calendar-date-weekend` styles: same visual treatment as disabled (grayed out, non-clickable)
- [x] 1.9 Update `.calendar-date-booked` styles: light red tinted background for fully booked dates
- [x] 1.10 Update `.btn-reserve` / Reserve button styles: larger padding, disabled state with opacity and cursor not-allowed, enabled state with distinct background

## 2. book_reservation.html Template

- [x] 2.1 Update calendar header HTML: ensure month/year label is in a `<span id="calendar-month-label">` and prev/next buttons have proper IDs and classes
- [x] 2.2 Update calendar grid HTML: keep the 7 day-of-week header divs with correct short labels (S, M, T, W, T, F, Sa)
- [x] 2.3 Update Reserve button: add `id="reserve-btn"`, `disabled` attribute, and appropriate CSS class
- [x] 2.4 Ensure hidden date input `id="selected-date"` is present for form submission

## 3. book_reservation.html Inline JavaScript

- [x] 3.1 Update calendar rendering function to display month and year in the header label (e.g., "July 2026")
- [x] 3.2 Update date cell rendering: create cells with square styling, centered day number, and correct CSS classes for available/disabled/weekend states
- [x] 3.3 Add weekend detection: skip rendering clickable cells for dates where `getDay()` returns 0 (Sunday) or 6 (Saturday), applying `.calendar-date-disabled` class
- [x] 3.4 Add past date detection: apply `.calendar-date-disabled` class for dates before today
- [x] 3.5 Update click handler: set `.selected` class on clicked date, populate hidden input with `YYYY-MM-DD` format, enable Reserve button
- [x] 3.6 Update month navigation: on prev/next click, clear selected date, disable Reserve button, re-render grid for new month, update header label
- [x] 3.7 Disable previous arrow when on current month (already exists — verify it still works with new styles)

## 4. book.html Template

- [x] 4.1 Update calendar header HTML: match the same structure as book_reservation.html (month/year label, prev/next buttons)
- [x] 4.2 Update calendar grid HTML: keep the 7 day-of-week header divs with correct short labels
- [x] 4.3 Ensure Reserve/booking button has `disabled` attribute and correct CSS class on page load

## 5. booking.js (External Script for book.html)

- [x] 5.1 Update calendar rendering function to display month and year in the header label
- [x] 5.2 Update date cell rendering: create square cells with centered day number and correct CSS classes
- [x] 5.3 Add weekend detection: apply disabled styling and prevent click for Saturday/Sunday dates
- [x] 5.4 Add past date detection: apply disabled styling for dates before today
- [x] 5.5 Update availability data rendering: apply seat badge, booked styling, and available styling per the new CSS classes
- [x] 5.6 Update month navigation: clear selection, disable button, re-render, refresh availability data
- [x] 5.7 Verify prev arrow disabled state on current month works correctly

## 6. Responsive and Accessibility Checks

- [x] 6.1 Verify calendar grid cells maintain minimum 40x40px touch target on mobile viewport (< 768px)
- [x] 6.2 Verify focus indicators are visible on calendar date cells and nav buttons when navigating with keyboard
- [x] 6.3 Verify ARIA attributes: date cells have appropriate `role` and `aria-label` for screen readers
- [x] 6.4 Verify color contrast meets WCAG AA for all text and interactive elements in the calendar
