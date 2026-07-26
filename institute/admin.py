from django.contrib import admin

from .models import BrandAsset, Institute, SocialMediaLink


class SocialMediaLinkInline(admin.TabularInline):
    model = SocialMediaLink
    extra = 1


class BrandAssetInline(admin.TabularInline):
    model = BrandAsset
    extra = 1


@admin.register(Institute)
class InstituteAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone_number', 'email', 'years_of_experience', 'students_taught_count']
    inlines = [SocialMediaLinkInline, BrandAssetInline]
