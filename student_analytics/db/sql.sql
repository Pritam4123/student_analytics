Table 1 Students

CREATE TABLE students (
    student_id VARCHAR(10) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    age INT CHECK (age BETWEEN 5 AND 25),
    grade_level INT CHECK (grade_level BETWEEN 1 AND 12),
    parent_education VARCHAR(50),
    internet_access BOOLEAN,
    lunch_type VARCHAR(30),
    extra_activities BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


Table 2 student_performance

CREATE TABLE student_performance (
    performance_id SERIAL PRIMARY KEY,
    student_id VARCHAR(10) REFERENCES students(student_id) ON DELETE CASCADE,
    math_score INT CHECK (math_score BETWEEN 0 AND 100),
    reading_score INT CHECK (reading_score BETWEEN 0 AND 100),
    writing_score INT CHECK (writing_score BETWEEN 0 AND 100),
    attendance_rate NUMERIC(5,2) CHECK (attendance_rate BETWEEN 0 AND 100),
    study_hours NUMERIC(4,2) CHECK (study_hours BETWEEN 0 AND 24),
    final_result VARCHAR(10),
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


STAGING TABLE (RAW CSV INGESTION)

CREATE TABLE student_data_staging (
    student_id VARCHAR(10),
    name VARCHAR(100),
    gender VARCHAR(10),
    age INT,
    grade_level INT,
    math_score INT,
    reading_score INT,
    writing_score INT,
    attendance_rate NUMERIC,
    parent_education VARCHAR(50),
    study_hours NUMERIC,
    internet_access VARCHAR(10),
    lunch_type VARCHAR(30),
    extra_activities VARCHAR(10),
    final_result VARCHAR(10)
);


SELECT COUNT(*) FROM public.student_data_staging;


CLEAN & INSERT INTO students

INSERT INTO students (
    student_id,
    full_name,
    gender,
    age,
    grade_level,
    parent_education,
    internet_access,
    lunch_type,
    extra_activities
)
SELECT
    student_id,
    name,
    gender,
    age,
    grade_level,
    parent_education,
    CASE WHEN internet_access = 'Yes' THEN TRUE ELSE FALSE END,
    lunch_type,
    CASE WHEN extra_activities = 'Yes' THEN TRUE ELSE FALSE END
FROM student_data_staging;


SELECT COUNT(*) FROM students;


SELECT *
FROM students
LIMIT 5;



INSERT INTO student_performance

INSERT INTO student_performance (
    student_id,
    math_score,
    reading_score,
    writing_score,
    attendance_rate,
    study_hours,
    final_result
)
SELECT
    student_id,
    math_score,
    reading_score,
    writing_score,
    attendance_rate,
    study_hours,
    final_result
FROM student_data_staging;



SELECT COUNT(*) FROM student_performance;


PROFESSIONAL VERIFICATION QUERY

SELECT
    s.full_name,
    sp.math_score,
    sp.reading_score,
    sp.writing_score,
    sp.attendance_rate,
    sp.final_result
FROM students s
JOIN student_performance sp
    ON s.student_id = sp.student_id
ORDER BY s.student_id;


