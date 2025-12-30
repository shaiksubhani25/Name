from rest_framework import serializers
from .models import Resume, JobDescription, ATSResult

class ResumeSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Resume
        fields = [
            'id',
            'username',
            'title',
            'content',
            'created_at',
        ]
        read_only_fields = ['created_at']


class JobDescriptionSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = JobDescription
        fields = [
            'id',
            'username',
            'role',
            'description',
        ]


class ATSResultSerializer(serializers.ModelSerializer):
    resume_title = serializers.CharField(source='resume.title', read_only=True)
    job_role = serializers.CharField(source='job.role', read_only=True)

    class Meta:
        model = ATSResult
        fields = [
            'id',
            'resume',
            'resume_title',
            'job',
            'job_role',
            'score',
            'matched_keywords',
        ]
