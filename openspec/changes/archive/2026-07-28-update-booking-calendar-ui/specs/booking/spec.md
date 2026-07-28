## MODIFIED Requirements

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
