
from django.shortcuts import render, redirect
from bson.objectid import ObjectId
import re
from shared.mongodb import (
    employees_collection,
    projects_collection,
    tasks_collection,
    attendance_collection,
    leave_requests_collection,
    notifications_collection,
    reports_collection,
    settings_collection
)


def home(request):

    # Dashboard Statistics
    total_employees = employees_collection.count_documents({})
    total_projects = projects_collection.count_documents({})

    # Project Progress Chart Statistics
    completed_projects = projects_collection.count_documents({
        "status": "Completed"
    })

    in_progress_projects = projects_collection.count_documents({
        "status": "In Progress"
    })

    pending_projects = projects_collection.count_documents({
        "status": "Pending"
    })
    
    total_tasks = tasks_collection.count_documents({})

    pending_tasks = tasks_collection.count_documents({
        "status": "Pending"
    })

    active_projects = projects_collection.count_documents({
        "status": "In Progress"
    })

    # Team Performance Statistics
    employee_list = list(employees_collection.find())

    team_labels = []
    total_assigned_data = []
    completed_tasks_data = []
    pending_tasks_data = []

    for employee in employee_list:

        employee_name = employee.get("name", "")

        if not employee_name:
            continue

        total_assigned = tasks_collection.count_documents({
            "assigned_to": employee_name
        })

        completed = tasks_collection.count_documents({
            "assigned_to": employee_name,
            "status": "Completed"
        })

        pending = tasks_collection.count_documents({
            "assigned_to": employee_name,
            "status": "Pending"
        })

        team_labels.append(f"Emp {len(team_labels) + 1}")
        total_assigned_data.append(total_assigned)
        completed_tasks_data.append(completed)
        pending_tasks_data.append(pending)

    team_chart_data = {
        "labels": team_labels,
        "total": total_assigned_data,
        "completed": completed_tasks_data,
        "pending": pending_tasks_data,
    }

    # Admin Settings
    admin_settings = settings_collection.find_one({
        "_id": "general"
    }) or {}

    # Upcoming Deadlines
    from datetime import datetime, date

    today = date.today().isoformat()

    upcoming_deadlines = list(
        tasks_collection.find({
            "due_date": {"$gte": today},
            "status": {"$ne": "Completed"}
        }).sort("due_date", 1).limit(5)
    )

    overdue_tasks = list(
        tasks_collection.find({
            "due_date": {"$lt": today},
            "status": {"$ne": "Completed"}
        }).sort("due_date", 1).limit(5)
    )
    # Unread Notification Count
    unread_notifications = notifications_collection.count_documents({
    "status": "Unread"
})
        # My Tasks
    my_tasks = list(
        tasks_collection.find({
            "status": {"$in": ["Pending", "In Progress"]}
        }).sort("_id", -1).limit(5)
    )
    context = {
        "unread_notifications": unread_notifications,
        "my_tasks": my_tasks,
        "upcoming_deadlines": upcoming_deadlines,
        "overdue_tasks": overdue_tasks,
        "team_chart_data": team_chart_data,
        "total_employees": total_employees,
        "total_projects": total_projects,
        "completed_projects": completed_projects,
        "in_progress_projects": in_progress_projects,
        "pending_projects": pending_projects,
        "total_tasks": total_tasks,
        "pending_tasks": pending_tasks,
        "active_projects": active_projects,

        "admin_name": admin_settings.get(
            "admin_name", "Admin"
        ),

        "admin_email": admin_settings.get(
            "admin_email", "admin@workflowx.com"
        ),

        "company_name": admin_settings.get(
            "company_name", "WorkFlowX"
        ),
    }

    return render(request, "core/home.html", context)


# EMPLOYEE MANAGEMENT
def employees(request):
    if request.method == "POST":
        employee = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "department": request.POST.get("department"),
            "designation": request.POST.get("designation"),
        }

        employees_collection.insert_one(employee)
        return redirect("employees")

    employee_list = list(employees_collection.find().sort("_id", -1))

    for employee in employee_list:
        employee["id"] = str(employee["_id"])

    return render(
        request,
        "core/employees.html",
        {"employees": employee_list}
    )


def edit_employee(request, employee_id):
    employee = employees_collection.find_one(
        {"_id": ObjectId(employee_id)}
    )

    if not employee:
        return redirect("employees")

    if request.method == "POST":
        updated_data = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "department": request.POST.get("department"),
            "designation": request.POST.get("designation"),
        }

        employees_collection.update_one(
            {"_id": ObjectId(employee_id)},
            {"$set": updated_data}
        )

        return redirect("employees")

    return render(
        request,
        "core/edit_employee.html",
        {"employee": employee}
    )


def delete_employee(request, employee_id):
    if request.method == "POST":
        employees_collection.delete_one(
            {"_id": ObjectId(employee_id)}
        )

    return redirect("employees")


# PROJECT MANAGEMENT
def projects(request):
    if request.method == "POST":
        project = {
            "name": request.POST.get("name"),
            "description": request.POST.get("description"),
            "manager": request.POST.get("manager"),
            "status": request.POST.get("status"),
        }

        projects_collection.insert_one(project)
        return redirect("projects")

    project_list = list(projects_collection.find().sort("_id", -1))

    for project in project_list:
        project["id"] = str(project["_id"])

    return render(
        request,
        "core/projects.html",
        {"projects": project_list}
    )


def edit_project(request, project_id):
    project = projects_collection.find_one(
        {"_id": ObjectId(project_id)}
    )

    if not project:
        return redirect("projects")

    if request.method == "POST":
        updated_data = {
            "name": request.POST.get("name"),
            "description": request.POST.get("description"),
            "manager": request.POST.get("manager"),
            "status": request.POST.get("status"),
        }

        projects_collection.update_one(
            {"_id": ObjectId(project_id)},
            {"$set": updated_data}
        )

        return redirect("projects")

    return render(
        request,
        "core/edit_project.html",
        {"project": project}
    )


def delete_project(request, project_id):
    if request.method == "POST":
        projects_collection.delete_one(
            {"_id": ObjectId(project_id)}
        )

    return redirect("projects")


# TASK MANAGEMENT
def tasks(request):
    if request.method == "POST":
        task = {
            "title": request.POST.get("title"),
            "description": request.POST.get("description"),
            "assigned_to": request.POST.get("assigned_to"),
            "priority": request.POST.get("priority"),
            "status": request.POST.get("status"),
            "due_date": request.POST.get("due_date"),
        }

        tasks_collection.insert_one(task)
        return redirect("tasks")

    task_list = list(tasks_collection.find().sort("_id", -1))

    for task in task_list:
        task["id"] = str(task["_id"])

    employee_list = list(employees_collection.find())

    return render(
        request,
        "core/tasks.html",
        {
            "tasks": task_list,
            "employees": employee_list
        }
    )


def delete_task(request, task_id):
    if request.method == "POST":
        tasks_collection.delete_one(
            {"_id": ObjectId(task_id)}
        )

    return redirect("tasks")


# ATTENDANCE MANAGEMENT
def attendance(request):
    if request.method == "POST":
        attendance_data = {
            "employee_name": request.POST.get("employee_name"),
            "date": request.POST.get("date"),
            "status": request.POST.get("status"),
            "check_in": request.POST.get("check_in"),
            "check_out": request.POST.get("check_out"),
        }

        attendance_collection.insert_one(attendance_data)
        return redirect("attendance")

    attendance_list = list(
        attendance_collection.find().sort("_id", -1)
    )

    employee_list = list(employees_collection.find())

    return render(
        request,
        "core/attendance.html",
        {
            "attendance": attendance_list,
            "employees": employee_list
        }
    )


# LEAVE REQUEST MANAGEMENT
def leave_requests(request):
    if request.method == "POST":
        leave_data = {
            "employee_name": request.POST.get("employee_name"),
            "leave_type": request.POST.get("leave_type"),
            "start_date": request.POST.get("start_date"),
            "end_date": request.POST.get("end_date"),
            "reason": request.POST.get("reason"),
            "status": "Pending"
        }

        leave_requests_collection.insert_one(leave_data)
        return redirect("leave_requests")

    leave_list = list(
        leave_requests_collection.find().sort("_id", -1)
    )

    employee_list = list(employees_collection.find())

    return render(
        request,
        "core/leave_requests.html",
        {
            "leaves": leave_list,
            "employees": employee_list
        }
    )

def notifications(request):

    if request.method == "POST":
        notification = {
            "title": request.POST.get("title"),
            "message": request.POST.get("message"),
            "status": "Unread"
        }

        notifications_collection.insert_one(notification)
        return redirect("notifications")

    notification_list = list(
        notifications_collection.find().sort("_id", -1)
    )

    return render(
        request,
        "core/notifications.html",
        {"notifications": notification_list}
    )
def reports(request):
    total_employees = employees_collection.count_documents({})
    total_projects = projects_collection.count_documents({})
    total_tasks = tasks_collection.count_documents({})
    total_attendance = attendance_collection.count_documents({})

    completed_tasks = tasks_collection.count_documents({
        "status": "Completed"
    })

    pending_tasks = tasks_collection.count_documents({
        "status": "Pending"
    })

    context = {
        "total_employees": total_employees,
        "total_projects": total_projects,
        "total_tasks": total_tasks,
        "total_attendance": total_attendance,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
    }

    return render(request, "core/reports.html", context)


def settings_view(request):
    current_settings = settings_collection.find_one(
        {"_id": "general"}
    ) or {}

    if request.method == "POST":
        updated_settings = {
            "company_name": request.POST.get("company_name"),
            "admin_email": request.POST.get("admin_email"),
            "timezone": request.POST.get("timezone"),
        }

        settings_collection.update_one(
            {"_id": "general"},
            {"$set": updated_settings},
            upsert=True
        )

        current_settings = settings_collection.find_one(
            {"_id": "general"}
        )

        return render(
            request,
            "core/settings.html",
            {"settings": current_settings, "saved": True}
        )

    return render(
        request,
        "core/settings.html",
        {"settings": current_settings, "saved": False}
    )

def dashboard_search(request):

    query = request.GET.get("q", "").strip()

    employees = []
    projects = []
    tasks = []

    if query:
        search_pattern = re.escape(query)

        search_fields = [
            "name",
            "title",
            "project_name",
            "task_name",
            "description",
            "email",
            "department",
            "role",
            "status",
            "assigned_to"
        ]

        search_query = {
            "$or": [
                {field: {"$regex": search_pattern, "$options": "i"}}
                for field in search_fields
            ]
        }

        employees = list(
            employees_collection.find(search_query).limit(10)
        )

        projects = list(
            projects_collection.find(search_query).limit(10)
        )

        tasks = list(
            tasks_collection.find(search_query).limit(10)
        )

    for employee in employees:
        employee["id"] = str(employee["_id"])

    for project in projects:
        project["id"] = str(project["_id"])

    for task in tasks:
        task["id"] = str(task["_id"])

    context = {
        "query": query,
        "employees": employees,
        "projects": projects,
        "tasks": tasks,
    }

    return render(request, "core/search_results.html", context)
