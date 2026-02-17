"""
Seed database with sample data for testing
"""
import sys
sys.path.insert(0, '.')

from app import create_app
from models import db, Classroom, Course, TimetableEntry, ClassroomStatus

def seed_database():
    """Populate database with sample data"""
    app = create_app('development')
    
    with app.app_context():
        # Clear existing data
        TimetableEntry.query.delete()
        ClassroomStatus.query.delete()
        Course.query.delete()
        Classroom.query.delete()
        
        # Create classrooms
        classrooms = [
            Classroom(room_number='101', building='Main Building', capacity=30),
            Classroom(room_number='102', building='Main Building', capacity=35),
            Classroom(room_number='201', building='Science Wing', capacity=40),
            Classroom(room_number='202', building='Science Wing', capacity=45),
            Classroom(room_number='301', building='Engineering Block', capacity=50),
            Classroom(room_number='Lab-1', building='Science Wing', capacity=25),
        ]
        db.session.add_all(classrooms)
        db.session.commit()
        print("✓ Added 6 classrooms")
        
        # Create courses
        courses = [
            Course(course_code='CS101', course_name='Introduction to Programming', instructor='Dr. John Smith', credits=3),
            Course(course_code='CS201', course_name='Data Structures', instructor='Dr. Sarah Johnson', credits=4),
            Course(course_code='MATH101', course_name='Calculus I', instructor='Prof. Michael Chen', credits=4),
            Course(course_code='PHYS101', course_name='Physics I', instructor='Dr. Emma Wilson', credits=4),
            Course(course_code='ENG101', course_name='English Literature', instructor='Prof. James Brown', credits=3),
            Course(course_code='CHEM101', course_name='Chemistry Fundamentals', instructor='Dr. Lisa Anderson', credits=3),
        ]
        db.session.add_all(courses)
        db.session.commit()
        print("✓ Added 6 courses")
        
        # Create timetable entries
        timetable_data = [
            # Monday
            TimetableEntry(course_id=1, classroom_id=1, day_of_week='Monday', start_time='09:00', end_time='10:30', status='scheduled'),
            TimetableEntry(course_id=2, classroom_id=2, day_of_week='Monday', start_time='10:45', end_time='12:15', status='scheduled'),
            TimetableEntry(course_id=3, classroom_id=3, day_of_week='Monday', start_time='13:00', end_time='14:30', status='scheduled'),
            
            # Tuesday
            TimetableEntry(course_id=4, classroom_id=4, day_of_week='Tuesday', start_time='09:00', end_time='10:30', status='scheduled'),
            TimetableEntry(course_id=5, classroom_id=5, day_of_week='Tuesday', start_time='10:45', end_time='12:15', status='scheduled'),
            TimetableEntry(course_id=6, classroom_id=6, day_of_week='Tuesday', start_time='14:00', end_time='16:00', status='scheduled'),
            
            # Wednesday
            TimetableEntry(course_id=1, classroom_id=2, day_of_week='Wednesday', start_time='09:00', end_time='10:30', status='scheduled'),
            TimetableEntry(course_id=2, classroom_id=3, day_of_week='Wednesday', start_time='10:45', end_time='12:15', status='scheduled'),
            TimetableEntry(course_id=3, classroom_id=1, day_of_week='Wednesday', start_time='13:00', end_time='14:30', status='scheduled'),
            
            # Thursday
            TimetableEntry(course_id=4, classroom_id=5, day_of_week='Thursday', start_time='09:00', end_time='10:30', status='scheduled'),
            TimetableEntry(course_id=5, classroom_id=4, day_of_week='Thursday', start_time='10:45', end_time='12:15', status='scheduled'),
            TimetableEntry(course_id=6, classroom_id=1, day_of_week='Thursday', start_time='14:00', end_time='16:00', status='scheduled'),
            
            # Friday
            TimetableEntry(course_id=1, classroom_id=3, day_of_week='Friday', start_time='09:00', end_time='10:30', status='scheduled'),
            TimetableEntry(course_id=2, classroom_id=4, day_of_week='Friday', start_time='10:45', end_time='12:15', status='scheduled'),
        ]
        db.session.add_all(timetable_data)
        db.session.commit()
        print("✓ Added 14 timetable entries")
        
        # Create classroom status
        statuses = [
            ClassroomStatus(classroom_id=1, is_occupied=True),
            ClassroomStatus(classroom_id=2, is_occupied=False),
            ClassroomStatus(classroom_id=3, is_occupied=True),
            ClassroomStatus(classroom_id=4, is_occupied=False),
            ClassroomStatus(classroom_id=5, is_occupied=True),
            ClassroomStatus(classroom_id=6, is_occupied=False),
        ]
        db.session.add_all(statuses)
        db.session.commit()
        print("✓ Added classroom status records")
        
        print("\nDatabase seeded successfully with test data!")
        print("\nSummary:")
        print(f"  - Classrooms: {Classroom.query.count()}")
        print(f"  - Courses: {Course.query.count()}")
        print(f"  - Timetable Entries: {TimetableEntry.query.count()}")
        print(f"  - Status Records: {ClassroomStatus.query.count()}")

if __name__ == '__main__':
    seed_database()
