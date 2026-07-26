from django.db import models

from courses.models import Course, Subject


class Tutor(models.Model):
    class TeachingMode(models.TextChoices):
        ONLINE = 'ONLINE', 'Online'
        OFFLINE = 'OFFLINE', 'Offline'
        HYBRID = 'HYBRID', 'Hybrid'

    full_name = models.CharField(max_length=150)
    photo = models.ImageField(upload_to='tutors/photos/', blank=True, null=True)
    subject = models.ForeignKey(
        Subject, related_name='tutors', on_delete=models.SET_NULL, null=True, blank=True
    )
    qualification = models.CharField(max_length=255, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    classes_taught = models.CharField(
        max_length=255, blank=True, help_text="e.g. 9th, 10th, 11th, 12th"
    )
    courses = models.ManyToManyField(Course, related_name='tutors', blank=True)
    exam_specialization = models.CharField(max_length=150, blank=True)
    teaching_mode = models.CharField(max_length=10, choices=TeachingMode.choices, default=TeachingMode.OFFLINE)
    available_days = models.CharField(max_length=150, blank=True)
    available_time = models.CharField(max_length=150, blank=True)
    location = models.CharField(max_length=255, blank=True)
    short_bio = models.TextField(blank=True)
    achievements = models.TextField(blank=True)
    languages_spoken = models.CharField(max_length=255, blank=True, help_text="Comma separated")
    demo_class_available = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['full_name']

    def __str__(self):
        return self.full_name
