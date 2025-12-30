from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer

# 🔹 List all jobs
class JobListAPI(generics.ListAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer


# 🔹 Job detail
class JobDetailAPI(generics.RetrieveAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer


# 🔹 Apply for a job
class ApplyJobAPI(generics.CreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        job_id = self.kwargs.get('job_id')
        job = Job.objects.get(id=job_id)

        if Application.objects.filter(job=job, user=self.request.user).exists():
            raise ValidationError("You already applied for this job.")

        serializer.save(user=self.request.user, job=job)


# 🔹 My applications
class MyApplicationsAPI(generics.ListAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(user=self.request.user)


# 🔹 Application detail
class ApplicationDetailAPI(generics.RetrieveAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(user=self.request.user)
