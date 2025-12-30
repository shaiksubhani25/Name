from rest_framework import serializers
from .models import Transformer, TestApp, Application


class TransformerSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(
        source='created_by.username',
        read_only=True
    )

    class Meta:
        model = Transformer
        fields = [
            'id',
            'title',
            'company_name',
            'location',
            'salary',
            'job_type',
            'experience_required',
            'skills_required',
            'description',
            'is_active',
            'created_at',
            'created_by',
            'created_by_username',
        ]
        read_only_fields = ['created_by', 'created_at']


class TestAppSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestApp
        fields = ['id', 'title']


class ApplicationSerializer(serializers.ModelSerializer):
    transformer_title = serializers.CharField(
        source='transformer.title',
        read_only=True
    )
    testapp_title = serializers.CharField(
        source='testapp.title',
        read_only=True
    )

    class Meta:
        model = Application
        fields = [
            'id',
            'transformer',
            'transformer_title',
            'testapp',
            'testapp_title',
            'applied_at',
        ]
        read_only_fields = ['applied_at']
