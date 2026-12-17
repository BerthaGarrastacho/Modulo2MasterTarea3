
-- Tabla games (MySQL)
SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS games (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    name  VARCHAR(150) NOT NULL,
    genre VARCHAR(50)  NOT NULL
) DEFAULT CHARSET = utf8mb4;

INSERT INTO games (id, name, genre) VALUES
(1, 'Grand Theft Auto V', 'Action-Adventure'),
(2, 'Red Dead Redemption 2', 'Action-Adventure'),
(3, 'The Legend of Zelda: Breath of the Wild', 'Action-Adventure'),
(4, 'The Legend of Zelda: Ocarina of Time', 'Action-Adventure'),
(5, 'God of War (2018)', 'Action-Adventure'),
(6, 'The Last of Us', 'Action-Adventure'),
(7, 'Uncharted 4: A Thief''s End', 'Action-Adventure'),
(8, 'Assassin''s Creed II', 'Action-Adventure'),
(9, 'Ghost of Tsushima', 'Action-Adventure'),
(10, 'Batman: Arkham City', 'Action-Adventure'),
(11, 'Pokémon Red/Blue', 'RPG'),
(12, 'The Elder Scrolls V: Skyrim', 'RPG'),
(13, 'The Witcher 3: Wild Hunt', 'RPG'),
(14, 'Elden Ring', 'RPG'),
(15, 'Final Fantasy VII', 'RPG'),
(16, 'Fallout 4', 'RPG'),
(17, 'Monster Hunter: World', 'RPG'),
(18, 'Diablo III', 'RPG'),
(19, 'Cyberpunk 2077', 'RPG'),
(20, 'Baldur''s Gate 3', 'RPG'),
(21, 'Call of Duty: Black Ops III', 'FPS'),
(22, 'Call of Duty 4: Modern Warfare', 'FPS'),
(23, 'Halo 3', 'FPS'),
(24, 'Counter-Strike 2', 'FPS'),
(25, 'Battlefield 3', 'FPS'),
(26, 'Overwatch', 'FPS'),
(27, 'Valorant', 'FPS'),
(28, 'Half-Life', 'FPS'),
(29, 'GoldenEye 007', 'FPS'),
(30, 'Doom (1993)', 'FPS'),
(31, 'Fortnite', 'Battle Royale'),
(32, 'PUBG: Battlegrounds', 'Battle Royale'),
(33, 'PUBG Mobile', 'Battle Royale'),
(34, 'Garena Free Fire', 'Battle Royale'),
(35, 'Apex Legends', 'Battle Royale'),
(36, 'Call of Duty: Warzone', 'Battle Royale'),
(37, 'Call of Duty: Mobile', 'Battle Royale'),
(38, 'Battlefield 6: REDSEC', 'Battle Royale'),
(39, 'Fall Guys', 'Battle Royale'),
(40, 'Naraka: Bladepoint', 'Battle Royale'),
(41, 'EA Sports FC / FIFA', 'Sports'),
(42, 'Wii Sports', 'Sports'),
(43, 'Madden NFL', 'Sports'),
(44, 'NBA 2K', 'Sports'),
(45, 'eFootball / Pro Evolution Soccer', 'Sports'),
(46, 'EA Sports College Football 25', 'Sports'),
(47, 'Rocket League', 'Sports'),
(48, 'Tony Hawk''s Pro Skater', 'Sports'),
(49, 'WWE 2K', 'Sports'),
(50, 'Football Manager', 'Sports'),
(51, 'Mario Kart 8 Deluxe', 'Racing'),
(52, 'Mario Kart Wii', 'Racing'),
(53, 'Mario Kart DS', 'Racing'),
(54, 'Gran Turismo 3: A-Spec', 'Racing'),
(55, 'Need for Speed: Underground', 'Racing'),
(56, 'Need for Speed: Most Wanted', 'Racing'),
(57, 'Forza Horizon 5', 'Racing'),
(58, 'Forza Motorsport', 'Racing'),
(59, 'Burnout 3: Takedown', 'Racing'),
(60, 'OutRun', 'Racing'),
(61, 'Super Smash Bros. Ultimate', 'Fighting'),
(62, 'Street Fighter II', 'Fighting'),
(63, 'Mortal Kombat 11', 'Fighting'),
(64, 'Tekken 7', 'Fighting'),
(65, 'Tekken 3', 'Fighting'),
(66, 'Street Fighter 6', 'Fighting'),
(67, 'Dragon Ball Xenoverse 2', 'Fighting'),
(68, 'Naruto Shippuden: Ultimate Ninja Storm 4', 'Fighting'),
(69, 'Super Smash Bros. Melee', 'Fighting'),
(70, 'Soulcalibur II', 'Fighting'),
(71, 'StarCraft II', 'Strategy'),
(72, 'Age of Empires II', 'Strategy'),
(73, 'Civilization VI', 'Strategy'),
(74, 'Command & Conquer: Red Alert', 'Strategy'),
(75, 'Warcraft III', 'Strategy'),
(76, 'Total War: Rome', 'Strategy'),
(77, 'XCOM 2', 'Strategy'),
(78, 'Stellaris', 'Strategy'),
(79, 'Hearts of Iron IV', 'Strategy'),
(80, 'Dune II', 'Strategy'),
(81, 'Minecraft', 'Survival/Sandbox'),
(82, 'Terraria', 'Survival/Sandbox'),
(83, 'Rust', 'Survival/Sandbox'),
(84, 'ARK: Survival Evolved', 'Survival/Sandbox'),
(85, 'Valheim', 'Survival/Sandbox'),
(86, 'Palworld', 'Survival/Sandbox'),
(87, 'The Forest', 'Survival/Sandbox'),
(88, 'Subnautica', 'Survival/Sandbox'),
(89, 'Don''t Starve', 'Survival/Sandbox'),
(90, 'DayZ', 'Survival/Sandbox'),
(91, 'Super Mario Bros.', 'Platformer'),
(92, 'New Super Mario Bros.', 'Platformer'),
(93, 'Super Mario World', 'Platformer'),
(94, 'Super Mario Bros. 3', 'Platformer'),
(95, 'Super Mario 64', 'Platformer'),
(96, 'Super Mario Odyssey', 'Platformer'),
(97, 'Sonic the Hedgehog', 'Platformer'),
(98, 'Crash Bandicoot', 'Platformer'),
(99, 'Donkey Kong Country', 'Platformer'),
(100, 'Hollow Knight', 'Platformer');

SELECT * FROM channels;


-- Tabla users (MySQL)
CREATE TABLE IF NOT EXISTS users (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    name     VARCHAR(150) NOT NULL,
    username VARCHAR(150) NOT NULL,
    email    VARCHAR(254) NOT NULL UNIQUE
) DEFAULT CHARSET = utf8mb4;

INSERT INTO users (id, name, username, email) VALUES
(1, 'Abel', 'photocuba', 'photocuba@gmail.com'),
(2, 'Ricardo', 'FotoForma', 'FotoForma@gmail.com'),
(3, 'Bertha2', 'bibis_con_B', 'bconbgmail.com'),
(4, 'Ricardo', 'StudioFormas', 'StudioFormas@gmail.com'),
(5, 'Bertha', 'Bbibitaclickart', 'bbart@gmail.com');

SELECT * FROM games;


-- Tabla channels (MySQL)
SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS channels (
    id   INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
) DEFAULT CHARSET = utf8mb4;

INSERT INTO channels (id, name) VALUES
(1, 'KaiCenat'),
(2, 'Ibai'),
(3, 'Ninja'),
(4, 'Auronplay'),
(5, 'Rubius'),
(6, 'xQc'),
(7, 'EasyLiker'),
(8, 'TheGrefg'),
(9, 'Juansguarnizo'),
(10, 'Tfue'),
(11, 'Shroud'),
(12, 'Jynxzi'),
(13, 'ElMariana'),
(14, 'Edu90'),
(15, 'ElSpreen'),
(16, 'Pokimane'),
(17, 'Sodapoppin'),
(18, 'caseoh_'),
(19, 'Clix'),
(20, 'Alanzoka'),
(21, 'TimTheTatman'),
(22, 'Riot Games'),
(23, 'Myth'),
(24, 'Tommyinnit'),
(25, 'SypherPK'),
(26, 'Coringa'),
(27, 'Mongraal'),
(28, 'AriGameplays'),
(29, 'Rivers_gg'),
(30, 'AdinRoss'),
(31, 'ESLCS'),
(32, 'NICKMERCS'),
(33, 'Quackity'),
(34, 'Summit1g'),
(35, 'Fortnite'),
(36, 'AMOURANTH'),
(37, 'Dream'),
(38, 'Moistcr1tikal'),
(39, 'Its_j0schi'),
(40, 'Robleis'),
(41, 'Squeezie'),
(42, 'NickEh30'),
(43, 'MontanaBlack88'),
(44, 'Elded'),
(45, 'Loltyler1'),
(46, 'Bugha'),
(47, 'IShowSpeed'),
(48, 'Tubbo'),
(49, 'Buster'),
(50, 'stableronaldo'),
(51, 'StRoGo'),
(52, '加藤純一うん〇ちゃん'),
(53, 'PGL'),
(54, 'fps_shaka'),
(55, 'たいじ_たいちゃんねる'),
(56, 'bySL4M'),
(57, '布団ちゃんと申します'),
(58, 'stylishnoob4'),
(59, 'yutapongo'),
(60, 'PGL_CS2'),
(61, 'ceros127'),
(62, 'ironmouse'),
(63, 'TheBurntPeanut_247'),
(64, 'k4sen'),
(65, 'Lazvell'),
(66, 'sasatikk'),
(67, '嬌兔'),
(68, 'stariy_bog'),
(69, 'cs2_paragon_ru'),
(70, 'Dmitry_Lixxx'),
(71, 'ゆゆうた押忍'),
(72, '超負荷'),
(73, 'leva2k'),
(74, 'けんき'),
(75, 'fl0m'),
(76, '虧皮'),
(77, 'maxim'),
(78, 'melharucos'),
(79, 'JLTomy'),
(80, '39daph'),
(81, '冠緯'),
(82, 'prost_dany'),
(83, 'PaulynhaTV'),
(84, 'BlackUFA'),
(85, 'samueletienne'),
(86, '哈耿'),
(87, 'ZLOYn'),
(88, 'Peereira7'),
(89, 'Dracon'),
(90, '西南69'),
(91, 'わいわいの生放送'),
(92, 'Ludwig'),
(93, 'JokerdTV'),
(94, '赤見かるび'),
(95, 'pelaajatcom'),
(96, 'あっさりしょこー'),
(97, 'SPYGEA'),
(98, 'わしだい'),
(99, 'singsing'),
(100, 'Dunduk');

SELECT * FROM channels;


-- Tabla relacion users - games (MySQL)
-- Requiere que las tablas users y games ya existan
CREATE TABLE IF NOT EXISTS users_games (
    user_id INT NOT NULL,
    game_id INT NOT NULL,
    PRIMARY KEY (user_id, game_id),
    CONSTRAINT fk_users_games_user
        FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_users_games_game
        FOREIGN KEY (game_id) REFERENCES games (id) ON DELETE CASCADE
);


-- Tabla relacion users - channels (MySQL)
-- Requiere que las tablas users y channels ya existan
CREATE TABLE IF NOT EXISTS users_channels (
    user_id    INT NOT NULL,
    channel_id INT NOT NULL,
    PRIMARY KEY (user_id, channel_id),
    CONSTRAINT fk_users_channels_user
        FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    CONSTRAINT fk_users_channels_channel
        FOREIGN KEY (channel_id) REFERENCES channels (id) ON DELETE CASCADE
);


-- Datos de users_games
INSERT INTO users_games (user_id, game_id) VALUES
(1, 1),
(1, 2),
(4, 5),
(4, 6),
(4, 7),
(1, 12)
ON DUPLICATE KEY UPDATE user_id = user_id;


-- Datos de users_channels
INSERT INTO users_channels (user_id, channel_id) VALUES
(1, 1),
(1, 2),
(1, 3),
(1, 100)
ON DUPLICATE KEY UPDATE user_id = user_id;

-- Para ver el resultado con nombres:

SELECT u.name, c.id AS channel_id, c.name AS channel
FROM users_channels uc
JOIN users u ON u.id = uc.user_id
JOIN channels c ON c.id = uc.channel_id
ORDER BY u.id, c.id;