# Booking Calendar UI

Browser-rendered calendar date-picker widget for the booking page, allowing customers to navigate months and select dates for seat reservations.

## Requirements

### Requirement: Calendar month and year header
The calendar widget SHALL display the current month and year (e.g., "July 2026") centered at the top of the calendar, flanked by previous and next navigation arrow buttons.

#### Scenario: Month header displays current month
- **WHEN** the calendar widget renders on page load
- **THEN** the header shows the current month name and year (e.g., "July 2026")

#### Scenario: Navigation arrows change month
- **WHEN** a user clicks the next arrow button
- **THEN** the header updates to show the next month and year, and the calendar grid re-renders with that month's dates

#### Scenario: Previous arrow disabled on current month
- **WHEN** the calendar is displaying the current month
- **THEN** the previous arrow button is visually disabled (grayed out, cursor not-allowed) and does not respond to clicks

### Requirement: Seven-column calendar grid
The calendar widget SHALL render dates in a 7-column grid with day-of-week header labels: S, M, T, W, T, F, Sa.

#### Scenario: Grid renders with day headers
- **WHEN** the calendar widget loads
- **THEN** a row of seven day-of-week labels (S, M, T, W, T, F, Sa) appears above the date grid

#### Scenario: Dates fill grid cells left to right
- **WHEN** the calendar renders a month
- **THEN** dates are placed in the correct column matching their day of the week, with leading empty cells for dates before the 1st

### Requirement: Date cells styled as square buttons
Each date cell in the calendar grid SHALL be styled as a clickable square with centered day number, consistent borders, and clear visual hover state.

#### Scenario: Available date cell appearance
- **WHEN** a date is available for booking (not past, not weekend, has showtimes)
- **THEN** the date cell displays as a bordered square with the day number centered, and shows a hover highlight on mouseover

#### Scenario: Selected date cell appearance
- **WHEN** a user clicks an available date cell
- **THEN** the cell receives a distinct selected style (e.g., colored background, bold border) indicating it is the active selection

### Requirement: Unavailable dates visually disabled
The calendar SHALL visually gray out and disable dates that are not bookable, including past dates and weekends (Saturday and Sunday).

#### Scenario: Past dates disabled
- **WHEN** a date falls before today's date
- **THEN** the cell is rendered with reduced opacity (grayed out) and is not clickable

#### Scenario: Weekend dates disabled
- **WHEN** a date falls on a Saturday or Sunday
- **THEN** the cell is rendered with reduced opacity (grayed out) and is not clickable

#### Scenario: Fully booked dates disabled
- **WHEN** all showtimes for a date have zero remaining seats
- **THEN** the cell is rendered with a distinct disabled style (e.g., red-tinted background) and is not clickable

### Requirement: Reserve button activation on date selection
The Reserve button below the calendar SHALL be disabled by default and become enabled only when a user selects a valid (available, non-past, non-weekend) date.

#### Scenario: Button disabled on load
- **WHEN** the booking page loads
- **THEN** the Reserve button is visually disabled and cannot be clicked

#### Scenario: Button enables on valid date selection
- **WHEN** a user clicks an available date cell
- **THEN** the Reserve button becomes enabled and visually indicates it is clickable

#### Scenario: Button disables on month navigation
- **WHEN** the user navigates to a different month using the prev/next arrows
- **THEN** the Reserve button resets to disabled state and the previous date selection is cleared

### Requirement: Classic date-picker visual style
The calendar widget SHALL be styled to resemble a standard date-picker control with clean borders, consistent spacing, and a neutral color palette.

#### Scenario: Calendar container styling
- **WHEN** the calendar widget renders
- **THEN** it appears within a contained box with defined borders, rounded corners, and appropriate padding, consistent with a typical date-picker widget

#### Scenario: Responsive calendar layout
- **WHEN** the calendar is viewed on a mobile device (viewport width < 768px)
- **THEN** the calendar grid cells resize appropriately and remain usable (minimum touch target size of 40x40px)