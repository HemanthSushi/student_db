import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from flask_login import login_required
from app import mysql

main = Blueprint('main', __name__)

# --- NEW HOME PAGE ROUTE ---
@main.route('/')
def index():
    return render_template('index.html')
# ---------------------------

@main.route('/dashboard')
@login_required
def dashboard():
    cur = mysql.connection.cursor()
    # 1. Total Count
    cur.execute("SELECT COUNT(*) as total FROM students")
    total_students = cur.fetchone()['total']
    
    # 2. Department Distribution
    cur.execute("""
        SELECT d.dept_name, COUNT(s.student_id) as count
        FROM departments d
        LEFT JOIN students s ON d.dept_id = s.dept_id
        GROUP BY d.dept_id, d.dept_name
    """)
    dept_data = cur.fetchall()

    # 3. RECENT STUDENTS
    cur.execute("SELECT * FROM students ORDER BY enrollment_date DESC LIMIT 5")
    recent_students = cur.fetchall()

    cur.close()
    return render_template('dashboard.html', 
                         total_students=total_students, 
                         dept_data=dept_data, 
                         recent_students=recent_students)

@main.route('/students')
@login_required
def view_students():
    page = request.args.get('page', 1, type=int)
    search_query = request.args.get('q', '')
    per_page = 10
    offset = (page - 1) * per_page
    
    cur = mysql.connection.cursor()
    
    if search_query:
        search_param = f"%{search_query}%"
        # 1. Get the List FIRST
        query = """
            SELECT s.*, d.dept_name 
            FROM students s 
            LEFT JOIN departments d ON s.dept_id = d.dept_id
            WHERE s.first_name LIKE %s OR s.last_name LIKE %s OR s.email LIKE %s
            ORDER BY s.first_name ASC, s.last_name ASC
            LIMIT %s OFFSET %s
        """
        cur.execute(query, (search_param, search_param, search_param, per_page, offset))
        students = cur.fetchall() 
        
        # 2. Get the Count SECOND
        count_query = """
            SELECT COUNT(*) as total FROM students 
            WHERE first_name LIKE %s OR last_name LIKE %s OR email LIKE %s
        """
        cur.execute(count_query, (search_param, search_param, search_param))
        total_records = cur.fetchone()['total']
    else:
        # 1. Get the List FIRST
        query = """
            SELECT s.*, d.dept_name 
            FROM students s 
            LEFT JOIN departments d ON s.dept_id = d.dept_id
            ORDER BY s.first_name ASC, s.last_name ASC
            LIMIT %s OFFSET %s
        """
        cur.execute(query, (per_page, offset))
        students = cur.fetchall()
        
        # 2. Get the Count SECOND
        cur.execute("SELECT COUNT(*) as total FROM students")
        total_records = cur.fetchone()['total']

    cur.close()
    
    total_pages = (total_records + per_page - 1) // per_page
    
    return render_template('students.html', 
                         students=students, 
                         page=page, 
                         total_pages=total_pages, 
                         search_query=search_query)

@main.route('/student/add', methods=['GET', 'POST'])
@login_required
def add_student():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM departments")
    departments = cur.fetchall()

    if request.method == 'POST':
        fname = request.form['first_name']
        lname = request.form['last_name']
        email = request.form['email']
        dept_id = request.form['dept_id']
        dob = request.form['dob']
        gender = request.form['gender']
        
        photo_filename = 'default.jpg'
        if 'photo' in request.files:
            file = request.files['photo']
            if file and file.filename != '':
                filename = secure_filename(file.filename)
                photo_filename = f"{uuid.uuid4().hex}_{filename}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], photo_filename))

        cur.execute("""
            INSERT INTO students (first_name, last_name, email, dept_id, photo_path, enrollment_date, dob, gender)
            VALUES (%s, %s, %s, %s, %s, CURDATE(), %s, %s)
        """, (fname, lname, email, dept_id, photo_filename, dob, gender))
        mysql.connection.commit()
        cur.close()
        flash('Student registered successfully!', 'success')
        return redirect(url_for('main.view_students'))

    cur.close()
    return render_template('form.html', departments=departments, action='Add')

@main.route('/student/delete/<int:id>', methods=['POST'])
@login_required
def delete_student(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM students WHERE student_id = %s", (id,))
    mysql.connection.commit()
    cur.close()
    flash('Student deleted.', 'info')
    return redirect(url_for('main.view_students'))