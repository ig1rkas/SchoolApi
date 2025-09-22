from flask import Flask, request, jsonify

from data import db_session
from data.teachers import Teacher
from data.students import Student
from data.class_data import Class

from errors import *

app = Flask(__name__)
app.config['SECRET_KEY'] = 'school_secret_key'
db_session.global_init("db/main.db")


@app.route("/")
def main():
    return "Hello, it's a SchoolApi app. U should work with api after route ./api"


@app.route("/api")
def api():
    return "Select /api/ class|student|teacher"


@app.route("/api/teacher/<id>", methods=['GET', 'POST', 'PATCH', 'DELETE'])
@app.route("/api/teacher/", methods=['GET', 'POST', 'PATCH', 'DELETE'])
def teacher(id=None):
    if request.method == "GET":
        if id is None:
            db_sess = db_session.create_session()
            teachers = db_sess.query(Teacher).all()
            data = list()
            for teacher in teachers:
                data.append({'id': teacher.id, 'name': teacher.name})
            answer = {'status': 200, "data": data}
            db_sess.close()
        else:
            db_sess = db_session.create_session()
            teacher_by_id = db_sess.query(
                Teacher).filter(Teacher.id == id).first()

            answer = {"status": 200, "data": {'id': teacher_by_id.id,
                                              'name': teacher_by_id.name}} if teacher_by_id is not None else {"status": 404}

    if request.method == "POST":
        try:
            data = request.get_json()
            if "name" not in list(data.keys()):
                raise DataError("not 'name' value in data.")
            if data['name'].__class__.__name__ != "str":
                raise ValueError("'name' should be a string")
            db_sess = db_session.create_session()
            teacher = Teacher()
            teacher.name = data['name']
            db_sess.add(teacher)
            db_sess.commit()
            db_sess.close()
            answer = {"status": 200}

        except Exception as error:
            print(error, 101010101010)
            answer = {"status": 500, 'reason': f"{error}"}

    if request.method == "PATCH":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        teacher_by_id = db_sess.query(Teacher).filter(Teacher.id == id).first()
        if teacher_by_id is None:
            answer = {"status": 404}
        else:
            data = request.get_json()
            if 'name' in data:
                teacher_by_id.name = data['name']
            answer = {"status": 200}
        db_sess.commit()
        db_sess.close()

    if request.method == "DELETE":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        teacher_by_id = db_sess.query(Teacher).filter(Teacher.id == id).first()
        if teacher_by_id is None:
            answer = {'status': 404}
        try:
            db_sess.delete(teacher_by_id)
            answer = {"status": 200}
            db_sess.commit()
            db_sess.close()
        except Exception as error:
            answer = {"status": 500, 'reason': f"{error}"}

    return jsonify(answer)


@app.route("/api/class/<id>", methods=['GET', 'POST', 'PATCH', 'DELETE'])
@app.route("/api/class/", methods=['GET', 'POST', 'PATCH', 'DELETE'])
def class_data_func(id=None):
    if request.method == "GET":
        if id is None:
            db_sess = db_session.create_session()
            classes = db_sess.query(Class).all()
            data = list()
            for class_data in classes:
                data.append({"id": class_data.id, "name": class_data.name,
                            "teacher_id": class_data.teacher_id})
            answer = {'status': 200, "data": data}
            db_sess.close()
        else:
            db_sess = db_session.create_session()
            class_data = db_sess.query(Class).filter(Class.id == id).first()

            answer = {"status": 200,
                      "data": {'id': class_data.id,
                               'name': class_data.name,
                               'teacher_id': class_data.teacher_id}} if class_data is not None else {"status": 404}

    if request.method == "POST":
        print(10000000000000000000000000000000)
        try:
            data = request.get_json()
            if "name" not in list(data.keys()):
                raise DataError("not 'name' value in data.")
            if "teacher_id" not in list(data.keys()):
                raise DataError("not 'teacher_id' value in data.")
            if data['name'].__class__.__name__ != "str":
                raise ValueError("'name' should be a string")
            if data['teacher_id'].__class__.__name__ != 'int':
                raise ValueError("'teacher_id' should be an int")
            db_sess = db_session.create_session()
            class_data = Class()
            class_data.name = data['name']
            class_data.teacher_id = data['teacher_id']
            db_sess.add(class_data)
            db_sess.commit()
            db_sess.close()
            answer = {"status": 200}

        except Exception as error:
            answer = {"status": 500, 'reason': f"{error}"}
        print(999999999999999999999)
        print(answer)

    if request.method == "PATCH":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        class_data = db_sess.query(Class).filter(Class.id == id).first()
        if class_data is None:
            answer = {"status": 404}
        else:
            data = request.get_json()
            if 'name' in data:
                class_data.name = data['name']
            if 'teacher_id' in data:
                class_data.teacher_id = data['teacher_id']
            answer = {"status": 200}
        db_sess.commit()
        db_sess.close()

    if request.method == "DELETE":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        class_data = db_sess.query(Class).filter(Class.id == id).first()
        if class_data is None:
            answer = {'status': 404}
        try:
            db_sess.delete(class_data)
            answer = {"status": 200}
            db_sess.commit()
            db_sess.close()
        except Exception as error:
            answer = {"status": 500, 'reason': f"{error}"}

    return jsonify(answer)


@app.route("/api/student/<id>", methods=['GET', 'POST', 'PATCH', 'DELETE'])
@app.route("/api/student/", methods=['GET', 'POST', 'PATCH', 'DELETE'])
def students(id=None):
    if request.method == "GET":
        if id is None:
            db_sess = db_session.create_session()
            students = db_sess.query(Student).all()
            data = list()
            for student in students:
                data.append({"id": student.id, "name": student.name,
                            "class_id": student.class_id, "marks": student.marks})
            answer = {'status': 200, "data": data}
            db_sess.close()
        else:
            db_sess = db_session.create_session()
            student = db_sess.query(Student).filter(Student.id == id).first()

            answer = {"status": 200,
                      "data": {'id': student.id,
                               'name': student.name,
                               'class_id': student.class_id,
                               'marks': student.marks}} if student is not None else {"status": 404}

    if request.method == "POST":
        try:
            data = request.get_json()
            if "name" not in list(data.keys()):
                raise DataError("not 'name' value in data.")
            if "class_id" not in list(data.keys()):
                raise DataError("not 'class_id' value in data.")
            if data['name'].__class__.__name__ != "str":
                raise ValueError("'name' should be a string")
            if data['class_id'].__class__.__name__ != 'int':
                raise ValueError("'class_id' should be an int")
            db_sess = db_session.create_session()
            student = Student()
            student.name = data['name']
            student.class_id = data['class_id']
            if 'marks' in data:
                print(data)
                student.marks = data['marks']
            db_sess.add(student)
            db_sess.commit()
            db_sess.close()
            answer = {"status": 200}

        except Exception as error:
            answer = {"status": 500, 'reason': f"{error}"}


    if request.method == "PATCH":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        student = db_sess.query(Student).filter(Student.id == id).first()
        if student is None:
            answer = {"status": 404}
        else:
            data = request.get_json()
            if 'name' in data:
                student.name = data['name']
            if 'class_id' in data:
                student.class_id = data['class_id']
            answer = {"status": 200}
        db_sess.commit()
        db_sess.close()

    if request.method == "DELETE":
        if id is None:
            return jsonify({'status': 500})
        db_sess = db_session.create_session()
        student = db_sess.query(Student).filter(Student.id == id).first()
        if student is None:
            answer = {'status': 404}
        try:
            db_sess.delete(student)
            answer = {"status": 200}
            db_sess.commit()
            db_sess.close()
        except Exception as error:
            answer = {"status": 500, 'reason': f"{error}"}

    return jsonify(answer)


app.run(debug=True)
