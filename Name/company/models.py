from django.db import models
from django.contrib.auth.models import User


class Skill(models.Model):
    SKILL_CHOICES = (
        ('html', 'HTML'),
        ('css', 'CSS'),
        ('javascript', 'JavaScript'),
        ('react', 'React'),
        ('angular', 'Angular'),
        ('python', 'Python'),
        ('django', 'Django'),
        ('node', 'Node.js'),
        ('mysql', 'MySQL'),
        ('postgresql', 'PostgreSQL'),
        ('git', 'Git'),
        ('docker', 'Docker'),
        ('fullstack', 'Full Stack Development'),
    )

    name = models.CharField(max_length=50, choices=SKILL_CHOICES, unique=True)

    def __str__(self):
        return self.get_name_display()


class Company(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='companies'
    )

    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    website = models.URLField(blank=True)
    location = models.CharField(max_length=100)

    skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name='companies'
    )

    description = models.TextField(blank=True)

    logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
