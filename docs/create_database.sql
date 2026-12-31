-- ============================================================
--  docs/create_database.sql
--  Run this in MySQL Workbench or MySQL Shell as root
--  to create the database and application user.
-- ============================================================

-- 1. Create the database with full Unicode support
CREATE DATABASE IF NOT EXISTS elearning_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

-- 2. Create a dedicated application user (change the password!)
CREATE USER IF NOT EXISTS 'elearning_user'@'localhost'
    IDENTIFIED BY 'ELearn@2024#Secure';

-- 3. Grant all privileges on the application database only
GRANT ALL PRIVILEGES ON elearning_db.* TO 'elearning_user'@'localhost';

-- 4. Apply privilege changes
FLUSH PRIVILEGES;

-- 5. Confirm
SELECT User, Host FROM mysql.user WHERE User = 'elearning_user';
SHOW GRANTS FOR 'elearning_user'@'localhost';

