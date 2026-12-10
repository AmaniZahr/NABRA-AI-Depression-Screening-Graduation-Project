-- Matches report Tables 28-30
CREATE TABLE Person (
  user_id       INT AUTO_INCREMENT PRIMARY KEY,
  first_name    VARCHAR(100) NOT NULL,
  email         VARCHAR(255) NOT NULL UNIQUE,
  phone_number  VARCHAR(20),
  password_hash VARCHAR(255) NOT NULL,
  is_admin      BOOLEAN NOT NULL DEFAULT FALSE,
  created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Screening_Questions (
  question_id    INT AUTO_INCREMENT PRIMARY KEY,
  question_text  TEXT NOT NULL,
  question_order INT NOT NULL,
  is_active      BOOLEAN NOT NULL DEFAULT TRUE
);

-- Rows exist only when the user chooses to save a result
CREATE TABLE Screening_Results (
  screening_id     INT AUTO_INCREMENT PRIMARY KEY,
  user_id          INT NOT NULL,
  screening_date   DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  classification   VARCHAR(20) NOT NULL,
  depression_score FLOAT,
  indicators       TEXT,
  explanation      TEXT,
  recommendations  TEXT,
  FOREIGN KEY (user_id) REFERENCES Person(user_id) ON DELETE CASCADE
);
