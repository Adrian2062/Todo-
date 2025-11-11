from django.db import models
# If there is any changes in models.py then always run following commands:
# python manage.py makemigrations
# python manage.py migrate
# Create your models here.
class Todo(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title