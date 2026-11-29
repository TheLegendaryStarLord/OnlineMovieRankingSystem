-- Database initialization script
-- Every column has a value (no NULLs). Insert order: Movies, Users, UserReviews, UserWatchList.
USE movie_ranker;

-- ---------- Movies (using TMDB ids) ----------
-- PosterIMG value = placeholder until TMDB API fills in poster URLs.
INSERT INTO Movies (MovieID, Name, Description, MatureRating, ReleaseDate, Language, PosterIMG) VALUES
(550, 'Fight Club', 'An insomniac office worker and a soap salesman start an underground fight club that spirals out of control.', 'R', '1999-10-15', 'en', '/static/images/no_poster.png'),
(278, 'The Shawshank Redemption', 'A banker wrongly convicted of murder forms a lasting friendship in prison and never gives up hope.', 'R', '1994-09-23', 'en', '/static/images/no_poster.png'),
(238, 'The Godfather', 'The aging patriarch of a crime dynasty hands control of his empire to his reluctant youngest son.', 'R', '1972-03-14', 'en', '/static/images/no_poster.png'),
(155, 'The Dark Knight', 'Batman faces the Joker, a criminal mastermind who pushes Gotham City into chaos.', 'PG-13', '2008-07-16', 'en', '/static/images/no_poster.png'),
(680, 'Pulp Fiction', 'The lives of two hitmen, a boxer and a gangster''s wife intertwine in four tales of violence and redemption.', 'R', '1994-09-10', 'en', '/static/images/no_poster.png'),
(13, 'Forrest Gump', 'A kind-hearted man with a low IQ witnesses and influences several defining moments of American history.', 'PG-13', '1994-06-23', 'en', '/static/images/no_poster.png'),
(27205, 'Inception', 'A thief who steals secrets through dreams is offered a chance to plant an idea in a target''s mind.', 'PG-13', '2010-07-15', 'en', '/static/images/no_poster.png'),
(603, 'The Matrix', 'A hacker learns that reality is a simulation and joins a rebellion against its machine rulers.', 'R', '1999-03-30', 'en', '/static/images/no_poster.png'),
(157336, 'Interstellar', 'Explorers travel through a wormhole in search of a new home for humanity.', 'PG-13', '2014-11-05', 'en', '/static/images/no_poster.png'),
(496243, 'Parasite', 'A poor family schemes to become employed by a wealthy household, with unforeseen consequences.', 'R', '2019-05-30', 'ko', '/static/images/no_poster.png'),
(129, 'Spirited Away', 'A girl wanders into a world of spirits and must work in a bathhouse to free her parents.', 'PG', '2001-07-20', 'ja', '/static/images/no_poster.png'),
(98, 'Gladiator', 'A betrayed Roman general becomes a gladiator and seeks revenge on the corrupt emperor.', 'R', '2000-05-01', 'en', '/static/images/no_poster.png'),
(769, 'GoodFellas', 'The rise and fall of a young man who works his way up in the New York mob.', 'R', '1990-09-12', 'en', '/static/images/no_poster.png'),
(120, 'The Lord of the Rings: The Fellowship of the Ring', 'A hobbit and a fellowship of allies set out to destroy a powerful ring and defeat the Dark Lord.', 'PG-13', '2001-12-18', 'en', '/static/images/no_poster.png'),
(105, 'Back to the Future', 'A teenager is accidentally sent to 1955 and must make sure his parents fall in love.', 'PG', '1985-07-03', 'en', '/static/images/no_poster.png'),
(862, 'Toy Story', 'A cowboy doll feels threatened when a new space ranger toy becomes his owner''s favorite.', 'G', '1995-10-30', 'en', '/static/images/no_poster.png'),
(244786, 'Whiplash', 'A young jazz drummer is pushed to his limits by an abusive instructor.', 'R', '2014-10-10', 'en', '/static/images/no_poster.png'),
(419430, 'Get Out', 'A young Black man visits his white girlfriend''s family estate and uncovers a disturbing secret.', 'R', '2017-02-24', 'en', '/static/images/no_poster.png'),
(545611, 'Everything Everywhere All at Once', 'A laundromat owner is drawn into a multiverse adventure to save the world.', 'R', '2022-03-24', 'en', '/static/images/no_poster.png'),
(872585, 'Oppenheimer', 'The story of J. Robert Oppenheimer and the creation of the atomic bomb.', 'R', '2023-07-19', 'en', '/static/images/no_poster.png');

-- ---------- Users (test users) ----------
-- Test accounts use the same password: Password123
-- (hashes generated with werkzeug.security.generate_password_hash)
INSERT INTO Users (UserID, Username, Email, PasswordHash, TimeCreated, ProfileIMG) VALUES
(1, 'alexreels', 'alexreels@example.com', 'scrypt:32768:8:1$WjTObr3ST9Dbb1d5$08851ed341fa19051ec56ebeade1244d7f18427b3e492af9d32fb709b5e6c7cbd1c1a563280d062ba46021ba259ff4c9959ef24e3de87fcda750c508accb3ee6', '2026-09-06 12:00:00', '/static/images/default_avatar.png'),
(2, 'bingewatcher', 'bingewatcher@example.com', 'scrypt:32768:8:1$ZnianarvLkm6FSXN$780a07e74f83050a64735aeef4a48d48fd2fc04394da632b0adf05d9c1f279326f990e33c4a1c6d058625cd7ec89dd9090cfc56c72b952c2d39a462c703be41b', '2026-09-07 12:00:00', '/static/images/default_avatar.png'),
(3, 'cinephile_sam', 'cinephile_sam@example.com', 'scrypt:32768:8:1$lmS1FD6JgZbA5SqA$b2345c34261ec614475f952f178059c06b5cafec3fb95fa00834406fd9a822288b40800026be52ad841bc34c67855523ebc531086209bec9207bc9713b894984', '2026-09-08 12:00:00', '/static/images/default_avatar.png'),
(4, 'dailydrama', 'dailydrama@example.com', 'scrypt:32768:8:1$HzNS7jMudLJDj0LN$6c113906efe187631c9f4c83f88b2c5dc135c26ecbb0960aa2ca4958fa23e62dc04bb9949672646479f1b0cab79b9031d640b5fb9f8f882332184cd580454480', '2026-09-09 12:00:00', '/static/images/default_avatar.png'),
(5, 'filmfanatic', 'filmfanatic@example.com', 'scrypt:32768:8:1$LUabvwXkqxXBf6vE$39d42801c98e634ad25ad059eee5263fb88e71d0f9442d1e5d3abf3c3c3c75ea2add94e671a5282b95733c63ebff9c2fe133969442f2de890aa671aa95e06cbe', '2026-09-10 12:00:00', '/static/images/default_avatar.png'),
(6, 'gradingfilms', 'gradingfilms@example.com', 'scrypt:32768:8:1$Nr4scF1RhcuADktg$e44c2297979123ed2423d0fa2f19db6477c9854f8981f9606103b0c09ece7a6f756aba539ac7f34b6f622017180ce15c24bfc23bc26ed86a232f1bfdf9260656', '2026-09-11 12:00:00', '/static/images/default_avatar.png'),
(7, 'horrorhound', 'horrorhound@example.com', 'scrypt:32768:8:1$pvZ5UeV7JmvsBkKu$2f20a820fd0eeca60d242b922ce23fe52a8130e0374d1d6d0dafc34d7860f5a13dc68b0902665c77c5dc89d383c589b852678029ead8dcd252cffd2878363181', '2026-09-12 12:00:00', '/static/images/default_avatar.png'),
(8, 'indie_ivy', 'indie_ivy@example.com', 'scrypt:32768:8:1$aXOjaWOnJ1g7Yuq2$8bd6679e927cede933584aa84b2623567eae8adb33094460e8a77a10b5186971e4d44c9d68c155e7821055f601fa50c47187d3006ce15ada286f2dc20ad6d4da', '2026-09-13 12:00:00', '/static/images/default_avatar.png'),
(9, 'jumpcut_jay', 'jumpcut_jay@example.com', 'scrypt:32768:8:1$enY5h1Glg4BETisp$95c31ea3021aa451af061c2d90627bd319ca87df30a5860ab0adadadea48f3f25d95d96ebdc8784762e8fe72a5eed024f6aeff70d2c3aa49edded834cf3fb215', '2026-09-14 12:00:00', '/static/images/default_avatar.png'),
(10, 'kinoklub', 'kinoklub@example.com', 'scrypt:32768:8:1$rz3Pzf21wLfAzFua$a5dd58feba208896970129c37a79cce2d3a5f5b53a8c68fb1b38791e39c1dbc60555394cd201bfe3c0a564e1d40ecf1404b01b5c6bab95839fa89b1a1a72d3f2', '2026-09-15 12:00:00', '/static/images/default_avatar.png'),
(11, 'lensandlight', 'lensandlight@example.com', 'scrypt:32768:8:1$Xe7nFIJOGkvvu77q$522994085f6b6ad494824146283ee27d48bd96fc2334ee99430ef9f66138389b50849a593b79aacd7294aaf6b79d67d63a71e3893557be781e276c35d984a641', '2026-09-16 12:00:00', '/static/images/default_avatar.png'),
(12, 'moviemarathon', 'moviemarathon@example.com', 'scrypt:32768:8:1$tcWMsz7ON8ijAFV9$be30609735da5e8ce46870f738554d98ee15a51f0b20810c376d4292b005380ef174b0dd9a122fe088306a6616ec02c2a2be43adc8037460b3d6e0990517f188', '2026-09-17 12:00:00', '/static/images/default_avatar.png'),
(13, 'nightowl_nina', 'nightowl_nina@example.com', 'scrypt:32768:8:1$ZSyhH3cMNGhI6plm$8763b4a5586ac7c1a522bd0d44e742cc2c32fa14b1cdef86ad829f253b04f828cdb701166b86c86e938019362c6e7a20a62b8fa871fcde63797af54d619a1b13', '2026-09-18 12:00:00', '/static/images/default_avatar.png'),
(14, 'oscarwatch', 'oscarwatch@example.com', 'scrypt:32768:8:1$3170QOgbDdJvtA4G$0829f6fe09c70c5e63cef79bee7e4c0de92064a9fdcb698570692c705d55aea38a0266e24640a6a654dc242de1b4f14522d073edb565472b8d77afce84428ea1', '2026-09-19 12:00:00', '/static/images/default_avatar.png'),
(15, 'popcorn_pete', 'popcorn_pete@example.com', 'scrypt:32768:8:1$o7fZbrtjVKQIi4Xl$ba2888adfdcd3aa5788ebb10ce4bb0fb7d061ac7786afd937f62c00e9d3c946648fcf7821c65e683ed4cf6ececd7d39793216812eeb8d87ed60a8e59cc0c4efa', '2026-09-20 12:00:00', '/static/images/default_avatar.png'),
(16, 'quickflick', 'quickflick@example.com', 'scrypt:32768:8:1$fAfvE56eA8uL2sg3$be444d584311192130846ba9b25558c3c0fa026607fc1334ac52e83443c6bfb5c36afb35dafcbc0d54924ddb738e5445090a72f4ee7844cf493edc9bc7167315', '2026-09-21 12:00:00', '/static/images/default_avatar.png');

-- ---------- UserReviews ----------
INSERT INTO UserReviews (UserID, MovieID, Content, StarRating, PublishedDate, UpdateDate) VALUES
(1, 550, 'Twisty, stylish and endlessly rewatchable.', 5, '2026-10-02 19:15:00', '2026-10-02 19:15:00'),
(1, 278, 'A perfect story about hope. Easily one of my all-time favorites.', 5, '2026-10-03 21:00:00', '2026-10-03 21:00:00'),
(2, 155, 'Ledger''s Joker steals every scene.', 5, '2026-10-04 20:30:00', '2026-10-04 20:30:00'),
(2, 27205, 'Great concept, a bit heavy on exposition.', 4, '2026-10-05 18:45:00', '2026-10-06 09:10:00'),
(3, 238, 'The gold standard for crime dramas.', 5, '2026-10-06 22:05:00', '2026-10-06 22:05:00'),
(3, 680, 'Sharp dialogue and a fantastic soundtrack.', 4, '2026-10-07 20:00:00', '2026-10-07 20:00:00'),
(4, 13, 'Heartwarming, though it drags a little in the middle.', 4, '2026-10-08 17:20:00', '2026-10-08 17:20:00'),
(4, 862, 'Still holds up nearly thirty years later.', 5, '2026-10-09 15:40:00', '2026-10-09 15:40:00'),
(5, 603, 'Changed what action movies could look like.', 5, '2026-10-10 23:10:00', '2026-10-10 23:10:00'),
(5, 157336, 'Emotional and visually stunning. The score is incredible.', 4, '2026-10-11 19:55:00', '2026-10-12 08:30:00'),
(6, 496243, 'Brilliantly paced social thriller with a shocking turn.', 5, '2026-10-12 21:25:00', '2026-10-12 21:25:00'),
(6, 129, 'Gorgeous animation and a story full of imagination.', 5, '2026-10-13 16:00:00', '2026-10-13 16:00:00'),
(7, 419430, 'Tense and clever. The social commentary lands.', 4, '2026-10-14 22:40:00', '2026-10-14 22:40:00'),
(7, 550, 'Good, but I preferred the book.', 3, '2026-10-15 20:15:00', '2026-10-16 10:05:00'),
(8, 545611, 'Chaotic, funny and surprisingly moving.', 5, '2026-10-16 19:30:00', '2026-10-16 19:30:00'),
(8, 244786, 'Nerve-racking from start to finish.', 4, '2026-10-17 21:50:00', '2026-10-17 21:50:00'),
(9, 98, 'Epic scale and a strong lead performance.', 4, '2026-10-18 18:00:00', '2026-10-18 18:00:00'),
(9, 769, 'Scorsese at his best. The long tracking shot is unforgettable.', 5, '2026-10-19 22:20:00', '2026-10-19 22:20:00'),
(10, 120, 'A beautiful start to the trilogy.', 5, '2026-10-20 17:10:00', '2026-10-20 17:10:00'),
(10, 105, 'Pure fun with a clever script.', 4, '2026-10-21 20:45:00', '2026-10-21 20:45:00'),
(11, 872585, 'Gripping, though the three hours are demanding.', 4, '2026-10-22 19:05:00', '2026-10-23 07:50:00'),
(11, 155, 'Dark and smart. Slightly overlong.', 4, '2026-10-23 21:15:00', '2026-10-23 21:15:00'),
(12, 278, 'I cry every time at the ending.', 5, '2026-10-24 20:00:00', '2026-10-24 20:00:00'),
(12, 603, 'Revolutionary effects and a great premise.', 4, '2026-10-25 18:35:00', '2026-10-25 18:35:00'),
(13, 27205, 'My favorite Nolan film. Needs a second viewing.', 5, '2026-10-26 22:55:00', '2026-10-26 22:55:00'),
(13, 496243, 'Unpredictable and darkly funny.', 4, '2026-10-27 19:20:00', '2026-10-27 19:20:00'),
(14, 238, 'A masterpiece of storytelling and performance.', 5, '2026-10-28 21:40:00', '2026-10-28 21:40:00'),
(14, 13, 'Charming but a bit sentimental for my taste.', 3, '2026-10-29 16:25:00', '2026-10-30 11:00:00'),
(15, 862, 'A joy for all ages.', 4, '2026-10-30 15:00:00', '2026-10-30 15:00:00'),
(15, 545611, 'Inventive, but it lost me in the final act.', 3, '2026-10-31 23:30:00', '2026-10-31 23:30:00'),
(16, 129, 'My comfort movie. Every frame is a painting.', 5, '2026-11-01 14:10:00', '2026-11-01 14:10:00'),
(16, 157336, 'Left me speechless. The docking scene alone is worth it.', 5, '2026-11-02 20:05:00', '2026-11-02 20:05:00');

-- ---------- UserWatchList ----------
INSERT INTO UserWatchList (UserID, MovieID, DateAdded) VALUES
(1, 872585, '2026-11-03 10:00:00'),
(1, 244786, '2026-11-03 10:05:00'),
(2, 129, '2026-11-03 12:30:00'),
(2, 496243, '2026-11-04 09:15:00'),
(3, 603, '2026-11-04 13:45:00'),
(3, 419430, '2026-11-04 18:20:00'),
(4, 769, '2026-11-05 08:50:00'),
(4, 98, '2026-11-05 19:10:00'),
(5, 545611, '2026-11-05 21:00:00'),
(5, 120, '2026-11-06 11:25:00'),
(6, 105, '2026-11-06 14:40:00'),
(6, 238, '2026-11-06 20:30:00'),
(7, 157336, '2026-11-07 09:00:00'),
(7, 862, '2026-11-07 16:15:00'),
(8, 155, '2026-11-08 12:00:00'),
(8, 278, '2026-11-08 17:45:00'),
(9, 13, '2026-11-09 10:30:00'),
(10, 27205, '2026-11-09 15:20:00'),
(11, 550, '2026-11-10 13:10:00'),
(12, 872585, '2026-11-10 19:35:00'),
(13, 129, '2026-11-11 08:25:00'),
(14, 419430, '2026-11-11 21:05:00'),
(15, 244786, '2026-11-12 11:50:00'),
(16, 98, '2026-11-12 18:00:00');

-- ---------- Sync Movies.AvgReview with the seeded reviews ----------
UPDATE Movies SET AvgReview = COALESCE(
    (SELECT AVG(StarRating) FROM UserReviews WHERE UserReviews.MovieID = Movies.MovieID), 0);