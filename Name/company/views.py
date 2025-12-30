from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from .models import Skill, Company
from .serializers import SkillSerializer, CompanySerializer

# 🔹 List all skills
class SkillListAPI(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer


# 🔹 List companies (logged-in user)
class CompanyListAPI(generics.ListAPIView):
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)


# 🔹 Create company (with duplicate check)
class CompanyCreateAPI(generics.CreateAPIView):
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        name = serializer.validated_data.get('name')

        # ✅ Prevent duplicate company for same owner
        if Company.objects.filter(
            owner=self.request.user,
            name__iexact=name
        ).exists():
            raise ValidationError("You already created this company.")

        serializer.save(owner=self.request.user)


# 🔹 Company detail
class CompanyDetailAPI(generics.RetrieveAPIView):
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)


# 🔹 Update company
class CompanyUpdateAPI(generics.UpdateAPIView):
    serializer_class = CompanySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)


# 🔹 Delete company
class CompanyDeleteAPI(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)
