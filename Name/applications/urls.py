from django.urls import path
from .views import (
    JobListAPI,
    JobDetailAPI,
    ApplyJobAPI,
    MyApplicationsAPI,
    ApplicationDetailAPI,
)

urlpatterns = [
    path('jobs/', JobListAPI.as_view(), name='api_job_list'),
    path('jobs/<int:pk>/', JobDetailAPI.as_view(), name='api_job_detail'),

    path('apply/<int:job_id>/', ApplyJobAPI.as_view(), name='api_apply_job'),
    path('my-applications/', MyApplicationsAPI.as_view(), name='api_my_applications'),
    path('application/<int:pk>/', ApplicationDetailAPI.as_view(), name='api_application_detail'),
]
