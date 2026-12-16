from django.db import models
from students.models import Student


class Examination(models.Model):

    EXAM_TYPES = [
        ('Unit Test', 'Unit Test'),
        ('Mid Term', 'Mid Term'),
        ('Final Exam', 'Final Exam'),
        ('Practical', 'Practical'),
    ]

    name = models.CharField(max_length=150)
    exam_type = models.CharField(max_length=30, choices=EXAM_TYPES)
    academic_year = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Result(models.Model):

    examination = models.ForeignKey(
        Examination,
        on_delete=models.CASCADE,
        related_name='results'
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='results'
    )

    subject = models.CharField(max_length=100)
    total_marks = models.PositiveIntegerField()
    obtained_marks = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('examination', 'student', 'subject')

    @property
    def percentage(self):
        if self.total_marks > 0:
            return round(
                (self.obtained_marks / self.total_marks) * 100, 2
            )
        return 0

    def __str__(self):
        return f"{self.student} - {self.subject}"