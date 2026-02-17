# Classroom & Timetable Monitoring Web Application

A Flask-based web application for managing and monitoring classroom schedules and timetables in educational institutions.

## Features

- **Dashboard**: Overview of all classes, classrooms, and real-time occupancy status
- **Timetable Management**: Create, edit, view, and delete class schedules
- **Classroom Monitoring**: Track classroom status (occupied/empty) in real-time
- **Course Management**: Manage courses and instructors
- **Schedule Search**: Find classes by time, room, or course
- **RESTful API**: Complete API for integration with other systems

## Tech Stack

- **Backend**: Flask 3.0.0
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript
- **Server**: Werkzeug 3.0.1

## Project Structure

```
classroom-timetable-monitor/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── routes.py                # Application routes and API endpoints
│   ├── templates/               # HTML templates
│   │   ├── base.html            # Base template
│   │   ├── index.html           # Dashboard
│   │   ├── timetable.html       # Timetable view
│   │   ├── classroom.html       # Classroom management
│   │   ├── courses.html         # Course listing
│   │   └── add_class.html       # Schedule new class
│   └── static/                  # Static assets
│       ├── css/
│       │   └── style.css        # Application styles
│       └── js/
│           └── script.js        # Client-side JavaScript
├── config.py                    # Configuration settings
├── models.py                    # Database models
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── README.md                    # This file
└── .github/
    └── copilot-instructions.md  # Development guidelines
```

## Installation

1. **Clone the repository** (if applicable):
   ```bash
   git clone <repository-url>
   cd classroom-timetable-monitor
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python run.py
   ```

5. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## Usage

### Dashboard
The dashboard displays:
- Total number of classrooms
- Total number of courses
- Total scheduled classes
- Currently occupied classrooms

### Managing Classes
1. Go to **Schedule Class** page
2. Select course, classroom, day, and time
3. Click **Schedule Class** to add to the timetable

### Viewing Timetable
Navigate to **Timetable** to see all scheduled classes with details including:
- Course information
- Classroom location
- Scheduled time
- Current status

### Classroom Management
Track all classrooms with their:
- Room numbers
- Building locations
- Capacity
- Current occupancy status

## API Endpoints

### Classrooms
- `GET /api/classrooms` - Get all classrooms
- `POST /api/classrooms` - Create a new classroom
- `GET /api/classrooms/<id>` - Get classroom details
- `PUT /api/classrooms/<id>` - Update classroom

### Courses
- `GET /api/courses` - Get all courses
- `POST /api/courses` - Create a new course

### Timetable
- `GET /api/timetable` - Get all timetable entries
- `POST /api/timetable` - Create new timetable entry
- `PUT /api/timetable/<id>` - Update timetable entry
- `DELETE /api/timetable/<id>` - Delete timetable entry

### Classroom Status
- `GET /api/classroom-status` - Get all classroom statuses
- `PUT /api/classroom-status/<id>` - Update classroom occupancy

## Database Models

### Classroom
- Room number (unique)
- Building name
- Capacity

### Course
- Course code (unique)
- Course name
- Instructor
- Credits

### TimetableEntry
- Course reference
- Classroom reference
- Day of week
- Start/end time
- Status (scheduled, ongoing, completed, cancelled)

### ClassroomStatus
- Classroom reference
- Occupancy status
- Last updated timestamp

## Configuration

Edit `config.py` to modify:
- Database URI
- Debug mode
- Secret key
- Session timeout

## Development

### Running in Development Mode
```bash
python run.py
```

The application runs with:
- Debug mode enabled
- Hot reload on code changes
- Port 5000

### Creating the Database
The database is automatically created on first run. To reset:
```bash
rm classroom_monitor.db
python run.py
```

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify the port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database Issues
- Clear database: `rm classroom_monitor.db`
- Restart the application

### Dependencies Issues
- Reinstall packages: `pip install --upgrade -r requirements.txt`
- Check Python version: `python --version` (requires Python 3.7+)

## Future Enhancements

- User authentication and authorization
- Email notifications for schedule changes
- Mobile-responsive improvements
- Advanced analytics and reporting
- Integration with calendar systems
- Automated clash detection
- Student enrollment management
- Attendance tracking

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License. See LICENSE file for details.

## Support

For issues or questions:
1. Check existing issues
2. Review the documentation
3. Create a new issue with detailed information

## Contact

For more information about this project, please contact the development team.

---

**Last Updated**: February 2025
