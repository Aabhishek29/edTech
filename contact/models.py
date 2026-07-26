from django.db import models

from courses.models import Course


class Enquiry(models.Model):
    class Status(models.TextChoices):
        NEW = 'NEW', 'New'
        CONTACTED = 'CONTACTED', 'Contacted'
        CONVERTED = 'CONVERTED', 'Converted'
        CLOSED = 'CLOSED', 'Closed'

    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    course_interested = models.ForeignKey(
        Course, related_name='enquiries', on_delete=models.SET_NULL, null=True, blank=True
    )
    message = models.TextField(blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Enquiries"

    def __str__(self):
        return f"{self.name} - {self.phone} ({self.get_status_display()})"
