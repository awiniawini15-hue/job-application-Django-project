from django.urls import path
from .views import (JobapplicationListView,JobapplicationCreateView,JobapplicationUpdateView,JobapplicationDeleteView)
from .views import aboutPageView
urlpatterns=[
    path('',JobapplicationListView.as_view(),name="jobapplication_list"),
    path('add',JobapplicationCreateView.as_view(),name="jobapplication_add"),
    path('edit/<int:pk>',JobapplicationUpdateView.as_view(),name="jobapplication_edit"),
    path('delete/<int:pk>',JobapplicationDeleteView.as_view(),name="jobapplication_delete"),
    path('about/',aboutPageView.as_view(),name='about'),
    path('contact/',aboutPageView.as_view(),name='contact'),
]