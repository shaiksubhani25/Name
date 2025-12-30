from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from .models import Transformer, TestApp, Application
from .serializers import (
    TransformerSerializer,
    TestAppSerializer,
    ApplicationSerializer
)

# 🔹 List all active jobs
class TransformerListAPI(generics.ListAPIView):
    queryset = Transformer.objects.filter(is_active=True)
    serializer_class = TransformerSerializer


# 🔹 Job detail
class TransformerDetailAPI(generics.RetrieveAPIView):
    queryset = Transformer.objects.filter(is_active=True)
    serializer_class = TransformerSerializer


# 🔹 Create job (logged-in user)
class TransformerCreateAPI(generics.CreateAPIView):
    serializer_class = TransformerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


# 🔹 Jobs created by logged-in user
class MyTransformersAPI(generics.ListAPIView):
    serializer_class = TransformerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Transformer.objects.filter(created_by=self.request.user)


# 🔹 TestApp APIs
class TestAppListCreateAPI(generics.ListCreateAPIView):
    queryset = TestApp.objects.all()
    serializer_class = TestAppSerializer


class TestAppDetailAPI(generics.RetrieveAPIView):
    queryset = TestApp.objects.all()
    serializer_class = TestAppSerializer


# 🔹 Apply to a Transformer job
class ApplicationCreateAPI(generics.CreateAPIView):
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        transformer = serializer.validated_data.get('transformer')
        testapp = serializer.validated_data.get('testapp')

        # Optional duplicate protection
        if Application.objects.filter(
            transformer=transformer,
            testapp=testapp
        ).exists():
            raise ValidationError("Application already exists.")

        serializer.save()


# 🔹 List applications for a job
class JobApplicationsAPI(generics.ListAPIView):
    serializer_class = ApplicationSerializer

    def get_queryset(self):
        transformer_id = self.kwargs['transformer_id']
        return Application.objects.filter(transformer_id=transformer_id)
