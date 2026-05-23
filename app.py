from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []

@app.route('/')
def home():
    return render_template('home.html', students=students)

@app.route('/add', methods=['POST'])
def add_student():

    name = request.form['name']
    roll = request.form['roll']
    course = request.form['course']

    student = {
        'name': name,
        'roll': roll,
        'course': course
    }

    students.append(student)

    return redirect('/')

@app.route('/delete/<roll>')
def delete_student(roll):

    global students

    students = [
        student for student in students
        if student['roll'] != roll
    ]

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)