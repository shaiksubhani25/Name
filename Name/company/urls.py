from django.urls import path
from .views import (
    SkillListAPI,
    CompanyListAPI,
    CompanyCreateAPI,
    CompanyDetailAPI,
    CompanyUpdateAPI,
    CompanyDeleteAPI,
)

urlpatterns = [
    # Skills
    path('skills/', SkillListAPI.as_view(), name='api_skill_list'),

    # Companies
    path('companies/', CompanyListAPI.as_view(), name='api_company_list'),
    path('companies/create/', CompanyCreateAPI.as_view(), name='api_company_create'),
    path('companies/<int:pk>/', CompanyDetailAPI.as_view(), name='api_company_detail'),
    path('companies/<int:pk>/update/', CompanyUpdateAPI.as_view(), name='api_company_update'),
    path('companies/<int:pk>/delete/', CompanyDeleteAPI.as_view(), name='api_company_delete'),
]
