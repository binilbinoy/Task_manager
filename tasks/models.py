from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=50)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Task(models.Model):
    status = [
        ("Todo", "todo"),  # one todo: for storing in table while adding ,second one: for api
        ("In progress", "in progress"),
        ("Completed", "completed")
    ]

    # priority of each task
    priority = [
        ("low","low"),
        ("medium","medium"),
        ("high","high")
    ]
    task_title = models.CharField(max_length=100)
    task_desciption = models.TextField(blank=True)
    status = models.CharField(max_length=100, choices=status, default="Todo") # choices like enum
    priority= models.CharField(max_length=100, choices=priority, default="medium")
    due_date = models.DateField()
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True) #last updated
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.task_title