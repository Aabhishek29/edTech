from django.db import models


class Institute(models.Model):
    """Coaching/institute profile. Intended to hold a single row for the site."""

    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='institute/logo/', blank=True, null=True)
    tagline = models.CharField(max_length=255, blank=True)

    phone_number = models.CharField(max_length=20)
    whatsapp_number = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    address = models.TextField()
    google_maps_link = models.URLField(blank=True)
    opening_hours = models.CharField(max_length=255, blank=True, help_text="e.g. Mon-Sat 9AM-7PM")

    admission_enquiry_number = models.CharField(max_length=20, blank=True)
    support_hours = models.CharField(max_length=255, blank=True)

    students_taught_count = models.PositiveIntegerField(default=0)
    years_of_experience = models.PositiveIntegerField(default=0)

    brand_primary_color = models.CharField(max_length=7, blank=True, help_text="Hex code, e.g. #1A73E8")
    brand_secondary_color = models.CharField(max_length=7, blank=True)
    banner_image = models.ImageField(upload_to='institute/banner/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Institute Profile"
        verbose_name_plural = "Institute Profile"

    def __str__(self):
        return self.name


class SocialMediaLink(models.Model):
    class Platform(models.TextChoices):
        FACEBOOK = 'FACEBOOK', 'Facebook'
        INSTAGRAM = 'INSTAGRAM', 'Instagram'
        YOUTUBE = 'YOUTUBE', 'YouTube'
        TWITTER = 'TWITTER', 'Twitter/X'
        LINKEDIN = 'LINKEDIN', 'LinkedIn'
        TELEGRAM = 'TELEGRAM', 'Telegram'
        OTHER = 'OTHER', 'Other'

    institute = models.ForeignKey(Institute, related_name='social_links', on_delete=models.CASCADE)
    platform = models.CharField(max_length=20, choices=Platform.choices)
    url = models.URLField()

    def __str__(self):
        return f"{self.get_platform_display()} - {self.url}"


class BrandAsset(models.Model):
    class AssetType(models.TextChoices):
        CLASSROOM_PHOTO = 'CLASSROOM_PHOTO', 'Classroom photo'
        TEACHER_PHOTO = 'TEACHER_PHOTO', 'Teacher photo'
        STUDENT_ACTIVITY_PHOTO = 'STUDENT_ACTIVITY_PHOTO', 'Student activity photo'
        ICON = 'ICON', 'Icon'
        SOCIAL_MEDIA_GRAPHIC = 'SOCIAL_MEDIA_GRAPHIC', 'Social media graphic'

    institute = models.ForeignKey(Institute, related_name='brand_assets', on_delete=models.CASCADE)
    asset_type = models.CharField(max_length=30, choices=AssetType.choices)
    image = models.ImageField(upload_to='institute/brand_assets/')
    caption = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.get_asset_type_display()} - {self.caption or self.id}"
