-- Drop tables if they exist (for idempotency)
DROP TABLE IF EXISTS ratings;
DROP TABLE IF EXISTS movies;

-- Movies table
CREATE TABLE movies (
    movieId INT PRIMARY KEY,
    title VARCHAR(255),
    genres VARCHAR(255),
    year YEAR,
    director VARCHAR(255),
    writer VARCHAR(255),
    actors TEXT,
    plot TEXT,
    language VARCHAR(100),
    country VARCHAR(100),
    awards TEXT,
    imdb_rating DECIMAL(3,1),
    runtime VARCHAR(50)
);

-- Ratings table
CREATE TABLE ratings (
    userId INT,
    movieId INT,
    rating DECIMAL(2,1),
    timestamp BIGINT,
    PRIMARY KEY (userId, movieId),
    FOREIGN KEY (movieId) REFERENCES movies(movieId)
);
