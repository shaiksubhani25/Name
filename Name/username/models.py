from django.db import models
from django.conf import settings


class Transformer(models.Model):

    TITLE_CHOICES = [
        ('Python', 'Python'),
        ('Java', 'Java'),
        ('C++', 'C++'),
        ('full stack developer', 'full stack developer'),
        ('data analyst', 'data analyst'),
        ('data scientist', 'data scientist'),
        ('.net full stack developer', '.net full stack developer'),
        ('software testing', 'software testing'),
        ('Development and Operations', 'Development and Operations'),
        ('My Structured Query Language', 'My Structured Query Language'),
        ('react js full stack', 'react js full stack'),
        ('frontend frameworks', 'frontend frameworks'),
        ('Ai & Ml full stack developer', 'Ai & Ml full stack developer'),
    ]

    COMPANY_CHOICES = [
        ('Aerospace', 'Aerospace'),
        ('Bhanzu', 'Bhanzu'),
        ('Darwinbox', 'Darwinbox'),
        ('Ekincare', 'Ekincare'),
        ('Grabon', 'Grabon'),
        ('Neemans', 'Neemans'),
        ('Pure Ev', 'Pure Ev'),
        ('Skyroot', 'Skyroot'),
        ('Swiggy', 'Swiggy'),
        ('Skinkraft', 'Skinkraft'),
    ]

    LOCATION_CHOICES = [
        ('Hyderabad', 'Hyderabad'),
        ('Mumbai', 'Mumbai'),
        ('Pune', 'Pune'),
        ('Delhi', 'Delhi'),
        ('Chennai', 'Chennai'),
        ('Bengaluru', 'Bengaluru'),
        ('Kolkata', 'Kolkata'),
    ]

    JOB_TYPE_CHOICES = [
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
        ('Contract', 'Contract'),
    ]

    title = models.CharField(max_length=300, choices=TITLE_CHOICES)
    company_name = models.CharField(max_length=300, choices=COMPANY_CHOICES)
    location = models.CharField(max_length=500, choices=LOCATION_CHOICES)
    salary = models.IntegerField()
    job_type = models.CharField(max_length=100, choices=JOB_TYPE_CHOICES)
    experience_required = models.PositiveIntegerField()
    skills_required = models.TextField()
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='transformers'
    )

    def __str__(self):
        return self.title


class TestApp(models.Model):
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.title



class Application(models.Model):
    transformer = models.ForeignKey(
        Transformer,
        on_delete=models.CASCADE,
        related_name='job_applications'   # ✅ unique
    )


    testapp = models.ForeignKey(
        TestApp,   # ✅ correct reference
        on_delete=models.CASCADE
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.testapp.title} → {self.transformer.title}"