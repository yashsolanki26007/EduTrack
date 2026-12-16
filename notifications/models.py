from django.db import models
from students.models import Student


class Notification(models.Model):

    NOTIFICATION_TYPES = [
        ('Attendance', 'Attendance'),
        ('Fees', 'Fees'),
        ('Examination', 'Examination'),
        ('General', 'General'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    title = models.CharField(max_length=200)

    message = models.TextField()

    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES,
        default='General'
    )

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title