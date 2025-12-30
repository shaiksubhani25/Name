from django.urls import path
from .views import (
    ResumeListCreateAPI,
    ResumeDetailAPI,
    JobDescriptionListCreateAPI,
    JobDescriptionDetailAPI,
    ATSResultCreateAPI,
    ATSResultListAPI,
)

urlpatterns = [
    # Resume
    path('resumes/', ResumeListCreateAPI.as_view(), name='api_resume_list_create'),
    path('resumes/<int:pk>/', ResumeDetailAPI.as_view(), name='api_resume_detail'),

    # Job Description
    path('jobs/', JobDescriptionListCreateAPI.as_view(), name='api_job_list_create'),
    path('jobs/<int:pk>/', JobDescriptionDetailAPI.as_view(), name='api_job_detail'),

    # ATS
    path('ats/', ATSResultCreateAPI.as_view(), name='api_ats_create'),
    path('ats/results/', ATSResultListAPI.as_view(), name='api_ats_list'),
]
