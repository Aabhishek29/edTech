from django.core.validators import MinValueValidator
from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Course(models.Model):
    class Mode(models.TextChoices):
        ONLINE = 'ONLINE', 'Online'
        OFFLINE = 'OFFLINE', 'Offline'
        HYBRID = 'HYBRID', 'Hybrid'

    class AdmissionStatus(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        CLOSED = 'CLOSED', 'Closed'

    name = models.CharField(max_length=200)
    class_or_exam_level = models.CharField(
        max_length=150,
        help_text="e.g. Class 10, Class 12, JEE, NEET, UPSC",
    )
    subjects = models.ManyToManyField(Subject, related_name='courses', blank=True)
    duration = models.CharField(max_length=100, help_text="e.g. 6 months, 1 year")
    batch_timing = models.CharField(max_length=150, blank=True)
    mode = models.CharField(max_length=10, choices=Mode.choices, default=Mode.OFFLINE)
    fees = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    admission_status = models.CharField(
        max_length=10, choices=AdmissionStatus.choices, default=AdmissionStatus.OPEN
    )
    start_date = models.DateField(null=True, blank=True)
    who_can_join = models.CharField(max_length=255, blank=True)

    description = models.TextField(blank=True)
    what_students_will_learn = models.TextField(
        blank=True, help_text="One point per line"
    )
    study_material_included = models.BooleanField(default=False)
    test_series_included = models.BooleanField(default=False)
    doubt_classes_included = models.BooleanField(default=False)
    certificate_included = models.BooleanField(default=False)

    thumbnail = models.ImageField(upload_to='courses/thumbnails/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.class_or_exam_level})"
