from django.db import models

# Create your models here.

#TEACHER+SUBJECT
class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description= models.TextField(blank=True)



    def __str__(self):
        return self.name

class Teacher(models.Model):
    first_name= models.CharField(max_length=100)
    last_name= models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL, null=True, related_name='teachers')

    class Meta:
        unique_together = ('first_name', 'last_name', 'subject')

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"
    
#CLASS+STUDENT+SCHEDULE+GRADE

class SchoolClass(models.Model):
    name = models.CharField(max_length=20, unique=True)
    year = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} ({self.year})"


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE, related_name='students')

    class Meta:
        unique_together = ('first_name', 'last_name', 'school_class')

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.school_class}"
    
class Schedule(models.Model):
    WEEKDAYS = (
        (1, 'Monday'),
        (2, 'Tuesday'),
        (3, 'Wednesday'),
        (4, 'Thursday'),
        (5, 'Friday'),
        (6, 'Saturday'),
        (7, 'Sunday'),
    )
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE, related_name='schedules')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='schedules')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='schedules')
    day_of_week = models.IntegerField(choices=WEEKDAYS)
    start_time = models.TimeField()
    end_time = models.TimeField(null=True, blank=True)
    room = models.CharField(max_length=50, blank=True)

    class Meta:
        unique_together = ('school_class', 'subject', 'day_of_week', 'start_time')

    def __str__(self):
        return f"{self.school_class} - {self.subject} on {self.get_day_of_week_display()} at {self.start_time}"

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="grades")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="grades")
    value = models.DecimalField(max_digits=3, decimal_places=1)
    date = models.DateField(auto_now_add=False)

    class Meta:
        indexes = [
            models.Index(fields=['student', 'subject']),
        ]

    def __str__(self):
        return f"{self.student}: {self.subject} -> {self.value} ({self.date})"
