create database hotel_booking;
use hotel_booking;
select * from hotel_bookings_new;

 -- Find the total number of bookings for each hotel
 SELECT
    hotel,
    COUNT(*) AS total_bookings
FROM hotel_bookings_new
GROUP BY hotel;

-- Find the average lead time for each hotel.
SELECT
    hotel,
    ROUND(AVG(lead_time), 2) AS average_lead_time
FROM hotel_bookings_new
GROUP BY hotel;

-- Find total bookings and cancelled bookings for each hotel.
SELECT
    hotel,
    COUNT(*) AS total_bookings,
    SUM(is_canceled) AS cancelled_bookings
FROM hotel_bookings_new
GROUP BY hotel;

-- Find the total weekend nights, weekday nights, and total nights for each hotel.
SELECT
    hotel,
    SUM(stays_in_weekend_nights) AS weekend_nights,
    SUM(stays_in_week_nights) AS weekday_nights,
    SUM(
        stays_in_weekend_nights + stays_in_week_nights
    ) AS total_nights
FROM hotel_bookings_new
GROUP BY hotel;

-- Find the average number of adults and children for each hotel.
SELECT
    hotel,
    ROUND(AVG(adults), 2) AS average_adults,
    ROUND(AVG(children), 2) AS average_children
FROM hotel_bookings_new
GROUP BY hotel;

-- Find the number of bookings for each meal type.
SELECT
    meal,
    COUNT(*) AS total_bookings
FROM hotel_bookings_new
GROUP BY meal
ORDER BY total_bookings DESC;

-- Find the number of bookings for each arrival month.
SELECT
    arrival_date_month AS month,
    COUNT(*) AS total_bookings
FROM hotel_bookings_new
GROUP BY arrival_date_month
ORDER BY total_bookings DESC;

-- Rank Hotels by Number of Bookings
SELECT
    hotel,
    COUNT(*) AS total_bookings,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS booking_rank
FROM hotel_bookings_new
GROUP BY hotel;

-- Running Total of Bookings by Hotel
WITH monthly_bookings AS (
    SELECT
        hotel,
        arrival_date_year AS year,
        MONTH(
            STR_TO_DATE(arrival_date_month, '%M')
        ) AS month_number,
        COUNT(*) AS total_bookings
    FROM hotel_bookings_new
    GROUP BY
        hotel,
        arrival_date_year,
        arrival_date_month
)

SELECT
    hotel,
    year,
    month_number,
    total_bookings,
    SUM(total_bookings) OVER (
        PARTITION BY hotel
        ORDER BY year, month_number
    ) AS cumulative_bookings
FROM monthly_bookings
ORDER BY hotel, year, month_number;

-- compare the current month's bookings with the previous month's bookings using LAG().
WITH monthly_bookings AS (
    SELECT
        hotel,
        arrival_date_year AS year,
        MONTH(
            STR_TO_DATE(arrival_date_month, '%M')
        ) AS month_number,
        COUNT(*) AS total_bookings
    FROM hotel_bookings_new
    GROUP BY
        hotel,
        arrival_date_year,
        arrival_date_month
),

booking_comparison AS (
    SELECT
        hotel,
        year,
        month_number,
        total_bookings,
        LAG(total_bookings) OVER (
            PARTITION BY hotel
            ORDER BY year, month_number
        ) AS previous_month_bookings
    FROM monthly_bookings
)

SELECT
    hotel,
    year,
    month_number,
    total_bookings,
    previous_month_bookings,
    total_bookings - previous_month_bookings AS booking_change
FROM booking_comparison
ORDER BY hotel, year, month_number;