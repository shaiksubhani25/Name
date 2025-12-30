from rest_framework import serializers
from .models import Skill, Company

class SkillSerializer(serializers.ModelSerializer):
    display_name = serializers.CharField(source='get_name_display', read_only=True)

    class Meta:
        model = Skill
        fields = ['id', 'name', 'display_name']


class CompanySerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(source='owner.username', read_only=True)
    skills = serializers.PrimaryKeyRelatedField(
        queryset=Skill.objects.all(),
        many=True,
        required=False
    )

    class Meta:
        model = Company
        fields = [
            'id',
            'owner',
            'owner_username',
            'name',
            'email',
            'phone',
            'website',
            'location',
            'skills',
            'description',
            'logo',
            'created_at',
        ]
        read_only_fields = ['owner', 'created_at']
