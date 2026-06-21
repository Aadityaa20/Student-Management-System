from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

connection = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="12345",
    database="studentdb"
)

@app.route('/')
def index():
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    return render_template(
        'index.html',
        students=students,
        total=total
    )

@app.route('/add', methods=['POST'])
def add_student():

    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    phone = request.form['phone']
    gender = request.form['gender']
    dob = request.form['dob']
    address = request.form['address']

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO students
    (name,email,course,phone,gender,dob,address)
    VALUES(%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        name,
        email,
        course,
        phone,
        gender,
        dob,
        address
    ))

    connection.commit()

    return redirect('/')

@app.route('/delete/<int:id>')
def delete_student(id):

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (id,)
    )

    connection.commit()

    return redirect('/')

@app.route('/edit/<int:id>')
def edit_student(id):

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (id,)
    )

    student = cursor.fetchone()

    return render_template(
        'edit.html',
        student=student
    )

@app.route('/update/<int:id>', methods=['POST'])
def update_student(id):

    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    phone = request.form['phone']
    gender = request.form['gender']
    dob = request.form['dob']
    address = request.form['address']

    cursor = connection.cursor()

    cursor.execute("""
    UPDATE students
    SET
    name=%s,
    email=%s,
    course=%s,
    phone=%s,
    gender=%s,
    dob=%s,
    address=%s
    WHERE id=%s
    """,
    (
        name,
        email,
        course,
        phone,
        gender,
        dob,
        address,
        id
    ))

    connection.commit()

    return redirect('/')

@app.route('/search', methods=['POST'])
def search():

    keyword = request.form['keyword']

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE %s",
        ('%' + keyword + '%',)
    )

    students = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    return render_template(
        'index.html',
        students=students,
        total=total
    )

if __name__ == '__main__':
    app.run(debug=True)