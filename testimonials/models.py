from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from courses.models import Course


class Testimonial(models.Model):
    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Student'
        PARENT = 'PARENT', 'Parent'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)
    name = models.CharField(max_length=150)
    photo = models.ImageField(upload_to='testimonials/photos/', blank=True, null=True)
    course = models.ForeignKey(
        Course, related_name='testimonials', on_delete=models.SET_NULL, null=True, blank=True
    )
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(
        default=5, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"


class Topper(models.Model):
    name = models.CharField(max_length=150)
    photo = models.ImageField(upload_to='testimonials/toppers/', blank=True, null=True)
    exam = models.CharField(max_length=150)
    score_or_rank = models.CharField(max_length=100, help_text="e.g. AIR 45, 98%")
    year = models.PositiveIntegerField()
    course = models.ForeignKey(
        Course, related_name='toppers', on_delete=models.SET_NULL, null=True, blank=True
    )

    class Meta:
        ordering = ['-year']

    def __str__(self):
        return f"{self.name} - {self.exam} {self.year}"


class ExamResult(models.Model):
    exam_name = models.CharField(max_length=150)
    year = models.PositiveIntegerField()
    description = models.TextField(blank=True, help_text="Summary of results, e.g. pass percentage")
    result_image = models.ImageField(upload_to='testimonials/exam_results/', blank=True, null=True)
    course = models.ForeignKey(
        Course, related_name='exam_results', on_delete=models.SET_NULL, null=True, blank=True
    )

    class Meta:
        ordering = ['-year']

    def __str__(self):
        return f"{self.exam_name} {self.year}"


class GoogleReview(models.Model):
    reviewer_name = models.CharField(max_length=150)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    review_text = models.TextField()
    review_date = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['-review_date']

    def __str__(self):
        return f"{self.reviewer_name} - {self.rating}★"
