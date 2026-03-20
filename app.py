from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# Replace with your MongoDB Atlas connection string
client = MongoClient("mongodb+srv://miliyaeldhose_db_user:AWDOw96M3v2Fswcf@dbmsproject.upcophp.mongodb.net/?appName=dbmsproject")

db = client["student_db"]
collection = db["students"]


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        data = {
            "name": request.form['name'],
            "reg_no": request.form['reg_no'],
            "department": request.form['department'],
            "semester": request.form['semester'],
            "skills": request.form['skills'].split(','),
            "courses": request.form['courses'].split(',')
        }

        # Optional fields
        if request.form.get('internship'):
            data["internship"] = request.form['internship']

        collection.insert_one(data)
        return redirect('/students')

    return render_template('add_student.html')


@app.route('/students')
def view_students():
    students = list(collection.find())
    return render_template('view_students.html', students=students)

from bson.objectid import ObjectId

@app.route('/delete/<id>')
def delete_student(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect('/students')


@app.route('/edit/<id>', methods=['GET', 'POST'])
def edit_student(id):
    student = collection.find_one({"_id": ObjectId(id)})

    if request.method == 'POST':
        updated_data = {
            "name": request.form['name'],
            "department": request.form['department'],
            "semester": request.form['semester']
        }

        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": updated_data}
        )

        return redirect('/students')

    return render_template('edit_student.html', student=student)



if __name__ == '__main__':
    app.run(debug=True)