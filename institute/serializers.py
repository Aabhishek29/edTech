from rest_framework import serializers

from .models import BrandAsset, Institute, SocialMediaLink


class SocialMediaLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMediaLink
        fields = ['id', 'platform', 'url']


class BrandAssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrandAsset
        fields = ['id', 'asset_type', 'image', 'caption']


class InstituteSerializer(serializers.ModelSerializer):
    social_links = SocialMediaLinkSerializer(many=True, read_only=True)
    brand_assets = BrandAssetSerializer(many=True, read_only=True)

    class Meta:
        model = Institute
        fields = [
            'id', 'name', 'logo', 'tagline', 'phone_number', 'whatsapp_number',
            'email', 'address', 'google_maps_link', 'opening_hours',
            'admission_enquiry_number', 'support_hours', 'students_taught_count',
            'years_of_experience', 'brand_primary_color', 'brand_secondary_color',
            'banner_image', 'social_links', 'brand_assets', 'created_at', 'updated_at',
        ]
