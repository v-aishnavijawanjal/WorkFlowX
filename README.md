# Project Execution Platform

An Enterprise Project and Workforce Management System built to simplify project execution, employee management, task tracking, attendance, and team performance monitoring.

## About the Project

Project Execution Platform is a web-based application designed to help organizations manage their projects and workforce efficiently through a centralized dashboard.

## Key Features

- **Dashboard:** View project statistics, task status, deadlines, and team performance.
- **Employee Management:** Manage employee records.
- **Project Management:** Create, view, and manage projects.
- **Task Management:** Assign tasks, set priorities, and track progress.
- **Attendance Management:** Maintain employee attendance records.
- **Leave Management:** Manage employee leave requests.
- **Notifications:** Display important updates and notifications.
- **Reports:** View project and workforce-related reports.
- **Search:** Find relevant project information quickly.

## Technologies Used

- Python
- Django
- Flask
- MongoDB
- HTML5
- CSS3
- JavaScript
- Bootstrap

## Project Architecture

- Django – Main web application and backend.
- Flask – Notification microservice.
- MongoDB – Application data storage.
- HTML, CSS, JavaScript and Bootstrap – Frontend interface.

## Project Structure

```text
WorkFlowX/
│
├── django_backend/
│   ├── config/
│   ├── core/
│   └── templates/
│
├── flask_service/
│   ├── routes/
│   └── services/
│
├── frontend/
│   ├── css/
│   └── js/
│
├── shared/
├── docs/
├── .env.example
├── .gitignore
└── requirements.txt
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/v-aishnavijawanjal/WorkFlowX.git
```

2. Open the project folder:

```bash
cd WorkFlowX
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Configure environment variables using `.env.example` and ensure MongoDB is running.

5. Start the Django application:

```bash
python django_backend/manage.py runserver
```

6. Start the Flask microservice in another terminal:

```bash
python flask_service/app.py
```

## Future Enhancements

- Role-based access control.
- Advanced analytics and reporting.
- Real-time notifications.
- Improved employee-specific task tracking.
- Cloud deployment and API integrations.

## Author

**Vaishnavi Jawanjal**

GitHub: https://github.com/v-aishnavijawanjal
