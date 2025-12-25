STUDENT_PERFORMANCE_QUERY = """
SELECT
    s.student_id,
    s.full_name,
    sp.math_score,
    sp.reading_score,
    sp.writing_score,
    sp.attendance_rate,
    sp.study_hours,
    sp.final_result
FROM students s
JOIN student_performance sp
    ON s.student_id = sp.student_id;
"""
