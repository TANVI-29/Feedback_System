from django.db import models

# Create your models here.
# feedback/models.py


class Student(models.Model):
    gr_no = models.CharField(max_length=20, unique=True)   # GR Number (unique for each student)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)  
    roll_number = models.CharField(max_length=20)
    feedback_status = models.CharField(
        max_length=3,
        choices=[('Yes', 'Yes'), ('No', 'No')],
        default='No'
    )
    
    CLASS_CHOICES = [
        ('SE', 'SE'),
        ('TE', 'TE'),
        ('BE', 'BE'),
    ]
    student_class = models.CharField(max_length=2, choices=CLASS_CHOICES)

    division = models.CharField(max_length=10)

    BATCH_CHOICES = [
        ('b1', 'B1'),
        ('b2', 'B2'),
        ('b3', 'B3'),
        ('b4', 'B4'),
    ]
    lab_batch = models.CharField(max_length=2, choices=BATCH_CHOICES)

    ELECTIVE_CHOICES = [
        ('Statistics for Artificial Intelligence & Data Science', 'Statistics for Artificial Intelligence & Data Science'),
        ('Internet of Things', 'Internet of Things'),
        ('Advanced Algorithm', 'Advanced Algorithm'),
    ]
    elective = models.CharField(max_length=60, choices=ELECTIVE_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)  # track registration time

    def __str__(self):
        return f"{self.username} ({self.gr_no})"






class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    year = models.CharField(max_length=10)
    division = models.CharField(max_length=10)

    # Lab related fields
    lab = models.BooleanField(default=False)
    BATCH_CHOICES = [
        ('b1', 'B1'),
        ('b2', 'B2'),
        ('b3', 'B3'),
        ('b4', 'B4'),
    ]
    lab_batch = models.CharField(
        max_length=2,
        choices=BATCH_CHOICES,
        blank=True,   # optional in form
        null=True     # optional in DB
    )

    # Elective related fields
    elective = models.BooleanField(default=False, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


 # import your existing models

class Feedback(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    q1 = models.IntegerField()
    q2 = models.IntegerField()
    q3 = models.IntegerField()
    q4 = models.IntegerField()
    q5 = models.IntegerField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'teacher')
