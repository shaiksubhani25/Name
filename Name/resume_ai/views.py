from rest_framework import generics, permissions
from .models import Resume, JobDescription, ATSResult
from .serializers import (
    ResumeSerializer,
    JobDescriptionSerializer,
    ATSResultSerializer
)

# 🔹 Resume APIs
class ResumeListCreateAPI(generics.ListCreateAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ResumeDetailAPI(generics.RetrieveAPIView):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user)


# 🔹 Job Description APIs
class JobDescriptionListCreateAPI(generics.ListCreateAPIView):
    serializer_class = JobDescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return JobDescription.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class JobDescriptionDetailAPI(generics.RetrieveAPIView):
    serializer_class = JobDescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return JobDescription.objects.filter(user=self.request.user)


# 🔹 ATS Result APIs
class ATSResultCreateAPI(generics.CreateAPIView):
    serializer_class = ATSResultSerializer
    permission_classes = [permissions.IsAuthenticated]


class ATSResultListAPI(generics.ListAPIView):
    serializer_class = ATSResultSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ATSResult.objects.filter(
            resume__user=self.request.user
        )
