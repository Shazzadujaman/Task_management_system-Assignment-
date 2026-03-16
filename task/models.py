from django.db import models
from category.models import CategoryModel

# Create your models here.
class TaskModel(models.Model):
    Task_Title=models.CharField()
    TaskDescription=models.TextField()
    choice=[
        ('y','YES'),
        ('n','NO'),
    ]
    Is_completed=models.CharField(max_length=1 , choices=choice,default='n')
    Task_assigned_date=models.DateTimeField()
    category=models.ManyToManyField(CategoryModel)

    def __str__(self):
        return self.Task_Title
    