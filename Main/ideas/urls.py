# ideas/urls.py
from django.urls import path
from . import views

app_name = 'ideas'  # This is optional - if you use it, you need to use 'ideas:review_ideas' in templates

urlpatterns = [
    path('submit/', views.submit_idea, name='submit_idea'),
    path('my-ideas/', views.my_ideas, name='my_ideas'),
    path('review/', views.review_ideas, name='review_ideas'),
    path('<int:pk>/update-status/', views.update_idea_status, name='update_idea_status'),
    path('<int:pk>/delete/', views.delete_idea, name='delete_idea'),
    path('<int:pk>/', views.idea_detail, name='idea_detail'),
]