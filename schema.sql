CREATE DATABASE IF NOT EXISTS student_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE student_db;

CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'editor', 'viewer') DEFAULT 'admin',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS departments (
    dept_id INT AUTO_INCREMENT PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL UNIQUE,
    dept_code VARCHAR(10) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20),
    dob DATE NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    dept_id INT,
    gpa DECIMAL(3, 2) DEFAULT 0.00 CHECK (gpa >= 0.0 AND gpa <= 4.0),
    enrollment_date DATE NOT NULL,
    photo_path VARCHAR(255) DEFAULT 'default.jpg',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE INDEX idx_student_name ON students(last_name, first_name);
CREATE INDEX idx_student_email ON students(email);

INSERT INTO departments (dept_name, dept_code) VALUES
('Computer Science', 'CS'),
('Electrical Engineering', 'EE'),
('Business Administration', 'BA'),
('Mathematics', 'MATH');

INSERT INTO students (first_name, last_name, email, phone, dob, gender, dept_id, gpa,
enrollment_date) VALUES
('John', 'Doe', 'john.doe@university.edu', '555-0101', '2002-05-15', 'Male', 1, 3.8, '2023-09-01'),
('Jane', 'Smith', 'jane.smith@university.edu', '555-0102', '2001-11-20', 'Female', 1, 3.9, '2023-09-01'),
('Alice', 'Johnson', 'alice.j@university.edu', '555-0103', '2003-03-10', 'Female', 2, 3.5, '2024-01-15'),
('Bob', 'Brown', 'bob.b@university.edu', '555-0104', '2002-07-22', 'Male', 3, 2.9, '2023-09-01');
