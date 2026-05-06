from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

# ── Student Model ─────────────────────────────────────────
class Student(db.Model):
    __tablename__ = 'students'

    id     = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name   = db.Column(db.String(100), nullable=False)
    email  = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(100), default='General')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'course': self.course
        }

# ✅ Safe DB initialization (no crash if table exists)
with app.app_context():
    try:
        db.create_all()
        print("✅ Tables checked/created successfully")
    except Exception as e:
        print("⚠️ DB Init Error:", e)

# ── Routes ─────────────────────────────────────────

@app.route('/')
def home():
    return jsonify({'message': 'Student Registration API is running!'})

@app.route('/students', methods=['GET'])
def get_all_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])

@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    student = Student(
        name   = data['name'],
        email  = data['email'],
        course = data.get('course', 'General')
    )

    try:
        db.session.add(student)
        db.session.commit()
        return jsonify({
            'message': 'Student added!',
            'student': student.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    student = Student.query.get_or_404(id)
    return jsonify(student.to_dict())

@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({'message': 'Student deleted successfully!'})

# ── Local run (not used in Docker) ────────────────────────
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
