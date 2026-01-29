from django.shortcuts import render
def employee(request):
    employees = [
        {
            "name": "Alice Johnson",
            "job_title": "Software Engineer",
            "salary": 80000,
            "is_full_time": True
        },
        {
            "name": "Bob Smith",
            "job_title": "Designer",
            "salary": 45000,
            "is_full_time": False
        }
    ]

    return render(request, "index.html", {"employees": employees})
