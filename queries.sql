-- 1. Which movie has the highest average rating?
SELECT m.title, AVG(r.rating) AS avg_rating
FROM ratings r
JOIN movies m ON r.movieId = m.movieId
GROUP BY m.title
ORDER BY avg_rating DESC
LIMIT 1;

-- 2. Top 5 movie genres with highest average rating
SELECT g.genre, AVG(r.rating) AS avg_rating
FROM ratings r
JOIN movies m ON r.movieId = m.movieId
JOIN (
    SELECT movieId, SUBSTRING_INDEX(SUBSTRING_INDEX(genres, '|', numbers.n), '|', -1) AS genre
    FROM movies
    JOIN (
        SELECT 1 AS n UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4 UNION ALL SELECT 5
        UNION ALL SELECT 6 UNION ALL SELECT 7 UNION ALL SELECT 8
    ) numbers
    ON numbers.n <= LENGTH(genres) - LENGTH(REPLACE(genres, '|', '')) + 1
) g ON m.movieId = g.movieId
GROUP BY g.genre
ORDER BY avg_rating DESC
LIMIT 5;

-- 3. Director with the most movies
SELECT director, COUNT(*) AS movie_count
FROM movies
WHERE director IS NOT NULL
GROUP BY director
ORDER BY movie_count DESC
LIMIT 1;

-- 4. Average rating of movies released each year
SELECT m.year, AVG(r.rating) AS avg_rating
FROM ratings r
JOIN movies m ON r.movieId = m.movieId
WHERE m.year IS NOT NULL
GROUP BY m.year
ORDER BY m.year;
