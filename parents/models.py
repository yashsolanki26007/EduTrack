from django.db import models
from students.models import Student


class Parent(models.Model):

    RELATION_CHOICES = [
        ('Father', 'Father'),
        ('Mother', 'Mother'),
        ('Guardian', 'Guardian'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='parents'
    )

    name = models.CharField(max_length=150)

    relationship = models.CharField(
        max_length=20,
        choices=RELATION_CHOICES
    )

    email = models.EmailField(blank=True)

    phone = models.CharField(max_length=15)

    address = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.student}"