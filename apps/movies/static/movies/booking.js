(function () {
    "use strict";

    var movieSelect = document.getElementById("movie-select");
    var calendarGrid = document.getElementById("calendar-grid");
    var calendarPrompt = document.getElementById("calendar-prompt");
    var monthLabel = document.getElementById("calendar-month-label");
    var prevBtn = document.getElementById("prev-month");
    var nextBtn = document.getElementById("next-month");

    var today = new Date();
    var currentYear = today.getFullYear();
    var currentMonth = today.getMonth();
    var selectedMovieId = null;
    var availabilityData = {};

    var MONTH_NAMES = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ];

    function formatDate(date) {
        var y = date.getFullYear();
        var m = String(date.getMonth() + 1).padStart(2, "0");
        var d = String(date.getDate()).padStart(2, "0");
        return y + "-" + m + "-" + d;
    }

    function isPast(date) {
        var todayStart = new Date(today.getFullYear(), today.getMonth(), today.getDate());
        return date < todayStart;
    }

    function renderCalendar() {
        var dateCells = calendarGrid.querySelectorAll(".calendar-date");
        dateCells.forEach(function (cell) { cell.remove(); });

        monthLabel.textContent = MONTH_NAMES[currentMonth] + " " + currentYear;

        prevBtn.disabled = (currentYear === today.getFullYear() && currentMonth === today.getMonth());

        var firstDay = new Date(currentYear, currentMonth, 1).getDay();
        var daysInMonth = new Date(currentYear, currentMonth + 1, 0).getDate();

        for (var i = 0; i < firstDay; i++) {
            var empty = document.createElement("div");
            empty.className = "calendar-date calendar-date-empty";
            calendarGrid.appendChild(empty);
        }

        for (var day = 1; day <= daysInMonth; day++) {
            var date = new Date(currentYear, currentMonth, day);
            var dateStr = formatDate(date);
            var cell = document.createElement("div");
            cell.className = "calendar-date";
            cell.setAttribute("data-date", dateStr);
            cell.setAttribute("role", "button");
            cell.setAttribute("tabindex", "0");
            cell.setAttribute("aria-label", MONTH_NAMES[currentMonth] + " " + day + ", " + currentYear);

            var dayNum = document.createElement("span");
            dayNum.className = "calendar-date-number";
            dayNum.textContent = day;
            cell.appendChild(dayNum);

            var dayOfWeek = date.getDay();
            var isWeekendDay = (dayOfWeek === 0 || dayOfWeek === 6);

            if (isPast(date)) {
                cell.classList.add("calendar-date-disabled");
                cell.setAttribute("aria-disabled", "true");
            } else if (isWeekendDay) {
                cell.classList.add("calendar-date-weekend");
                cell.setAttribute("aria-disabled", "true");
            } else if (availabilityData[dateStr] !== undefined) {
                var info = availabilityData[dateStr];
                if (info.available_seats <= 0) {
                    cell.classList.add("calendar-date-booked");
                    cell.setAttribute("aria-disabled", "true");
                } else {
                    cell.classList.add("calendar-date-available");
                    var badge = document.createElement("span");
                    badge.className = "calendar-seat-badge";
                    badge.textContent = info.available_seats + " seats";
                    cell.appendChild(badge);

                    (function (showtimes) {
                        cell.addEventListener("click", function () {
                            if (showtimes.length === 1) {
                                window.location.href = "/reserve/" + showtimes[0].id + "/";
                            } else {
                                var chosen = prompt(
                                    "Multiple showtimes available:\n" +
                                    showtimes.map(function (s, i) {
                                        return (i + 1) + ". " + s.time + " (" + s.available_seats + " seats, $" + s.price + ")";
                                    }).join("\n") +
                                    "\nEnter number:"
                                );
                                var idx = parseInt(chosen, 10) - 1;
                                if (idx >= 0 && idx < showtimes.length) {
                                    window.location.href = "/reserve/" + showtimes[idx].id + "/";
                                }
                            }
                        });
                        cell.addEventListener("keydown", function (e) {
                            if (e.key === "Enter" || e.key === " ") {
                                e.preventDefault();
                                cell.click();
                            }
                        });
                    })(info.showtimes);
                }
            } else {
                cell.setAttribute("aria-disabled", "true");
            }

            calendarGrid.appendChild(cell);
        }

        calendarPrompt.style.display = selectedMovieId ? "none" : "block";
    }

    function fetchAvailability(movieId) {
        if (!movieId) {
            availabilityData = {};
            renderCalendar();
            return;
        }

        fetch("/api/availability/?movie_id=" + movieId)
            .then(function (response) {
                if (!response.ok) throw new Error("Failed to fetch availability");
                return response.json();
            })
            .then(function (data) {
                availabilityData = {};
                data.forEach(function (item) {
                    availabilityData[item.date] = item;
                });
                renderCalendar();
            })
            .catch(function () {
                availabilityData = {};
                renderCalendar();
            });
    }

    movieSelect.addEventListener("change", function () {
        selectedMovieId = this.value;
        fetchAvailability(selectedMovieId);
    });

    prevBtn.addEventListener("click", function () {
        currentMonth--;
        if (currentMonth < 0) {
            currentMonth = 11;
            currentYear--;
        }
        renderCalendar();
        if (selectedMovieId) fetchAvailability(selectedMovieId);
    });

    nextBtn.addEventListener("click", function () {
        currentMonth++;
        if (currentMonth > 11) {
            currentMonth = 0;
            currentYear++;
        }
        renderCalendar();
        if (selectedMovieId) fetchAvailability(selectedMovieId);
    });

    renderCalendar();
})();
