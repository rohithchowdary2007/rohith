from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Classroom(db.Model):
    """Classroom model"""
    __tablename__ = 'classrooms'
    
    id = db.Column(db.Integer, primary_key=True)
    room_number = db.Column(db.String(50), unique=True, nullable=False)
    building = db.Column(db.String(100))
    capacity = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    timetable_entries = db.relationship('TimetableEntry', backref='classroom', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Classroom {self.room_number}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'room_number': self.room_number,
            'building': self.building,
            'capacity': self.capacity
        }

class Course(db.Model):
    """Course model"""
    __tablename__ = 'courses'
    
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(20), unique=True, nullable=False)
    course_name = db.Column(db.String(200), nullable=False)
    instructor = db.Column(db.String(100))
    credits = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    timetable_entries = db.relationship('TimetableEntry', backref='course', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Course {self.course_code}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'course_code': self.course_code,
            'course_name': self.course_name,
            'instructor': self.instructor,
            'credits': self.credits
        }

class TimetableEntry(db.Model):
    """Timetable entry model"""
    __tablename__ = 'timetable_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    classroom_id = db.Column(db.Integer, db.ForeignKey('classrooms.id'), nullable=False)
    day_of_week = db.Column(db.String(10), nullable=False)  # Monday, Tuesday, etc.
    start_time = db.Column(db.String(5), nullable=False)    # HH:MM format
    end_time = db.Column(db.String(5), nullable=False)      # HH:MM format
    duration_minutes = db.Column(db.Integer)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, ongoing, completed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<TimetableEntry {self.course.course_code} - {self.day_of_week}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'course': self.course.to_dict(),
            'classroom': self.classroom.to_dict(),
            'day_of_week': self.day_of_week,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'status': self.status
        }

class ClassroomStatus(db.Model):
    """Real-time classroom status model"""
    __tablename__ = 'classroom_status'
    
    id = db.Column(db.Integer, primary_key=True)
    classroom_id = db.Column(db.Integer, db.ForeignKey('classrooms.id'), nullable=False)
    timetable_id = db.Column(db.Integer, db.ForeignKey('timetable_entries.id'))
    is_occupied = db.Column(db.Boolean, default=False)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    classroom = db.relationship('Classroom', backref='status_records')
    
    def __repr__(self):
        return f'<ClassroomStatus {self.classroom.room_number} - {"Occupied" if self.is_occupied else "Empty"}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'classroom_id': self.classroom_id,
            'is_occupied': self.is_occupied,
            'last_updated': self.last_updated.isoformat()
        }
