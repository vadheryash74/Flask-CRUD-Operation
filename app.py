from flask import Flask,request,jsonify
from database import get_connection

app=Flask(__name__)

@app.route('/student',methods=['POST'])

def create_student():

    data=request.get_json()

    if not data or not all(k in data for k in("name","age","course")):
        return jsonify({"error":"All Field Are Required" }),400
    try:
        age=int(data["age"])

        if age<=0:
            return jsonify({"error":"age must be Positive"}),400
    except(ValueError,TypeError):
        return jsonify({"Error":"Invalid Age"}),400

    conn=get_connection()
    cursor=conn.cursor()
    
    name=data["name"]
    age=int(data["age"])
    course=data["course"]

    query="""
        Insert Into students(name,age,course) values(%s,%s,%s)
        """

    value=(name,age,course)

    cursor.execute(query,value)

    conn.commit()

    student_id=cursor.lastrowid

    cursor.close()
    conn.close()

    return jsonify({
        "message":"Student Created Successfully",
        "id":student_id
    }),201

#read Student data
@app.route('/student',methods=['GET'])

def get_student():

    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    cursor.execute("Select *from students")
    student=cursor.fetchall()

    cursor.close()
    conn.close()

    return  jsonify(student),200

#Read Single Student

@app.route('/students/<int:id>',methods=['GET'])

def get_student_single(id):

    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    cursor.execute(
        "Select *from students Where Id=%s",
        (id,)
    )
    student=cursor.fetchone()

    cursor.close()
    conn.close()

    if student is None:
        return jsonify({"Error":"student not found"}),404
    return jsonify(student),200

#update Student
@app.route('/students/<int:id>',methods=['PUT'])

def update_student(id):
    data=request.get_json()

    if not data or not all(k in data for k in ("name","age","course")):
        return jsonify({"error":"All Field Are Required"}),400
    try:
        age=int(data["age"])
        if age <= 0:
            return jsonify({"error": "Age must be positive"}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid age"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    name=data["name"]
    age=int(data["age"])
    course=data["course"]

    query = """
        UPDATE students
        SET name = %s, age = %s, course = %s
        WHERE id = %s
    """
    value=(name,age,course)
    cursor.execute(query, (data["name"], age, data["course"], id))
    conn.commit()

    updated = cursor.rowcount

    cursor.close()
    conn.close()

    if updated == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully"}), 200


# DELETE STUDENT
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (id,)
    )

    conn.commit()
    deleted = cursor.rowcount

    cursor.close()
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"}), 200


if __name__ == '__main__':
    app.run(debug=True)
