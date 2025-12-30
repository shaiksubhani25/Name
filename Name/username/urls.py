from django.urls import path
from .views import (
    TransformerListAPI,
    TransformerDetailAPI,
    TransformerCreateAPI,
    MyTransformersAPI,
    TestAppListCreateAPI,
    TestAppDetailAPI,
    ApplicationCreateAPI,
    JobApplicationsAPI,
)

urlpatterns = [
    # Transformer (Jobs)
    path('transformers/', TransformerListAPI.as_view(), name='api_transformer_list'),
    path('transformers/<int:pk>/', TransformerDetailAPI.as_view(), name='api_transformer_detail'),
    path('transformers/create/', TransformerCreateAPI.as_view(), name='api_transformer_create'),
    path('transformers/my/', MyTransformersAPI.as_view(), name='api_my_transformers'),

    # TestApp
    path('testapps/', TestAppListCreateAPI.as_view(), name='api_testapp_list_create'),
    path('testapps/<int:pk>/', TestAppDetailAPI.as_view(), name='api_testapp_detail'),

    # Applications
    path('applications/apply/', ApplicationCreateAPI.as_view(), name='api_apply'),
    path(
        'applications/job/<int:transformer_id>/',
        JobApplicationsAPI.as_view(),
        name='api_job_applications'
    ),
]
