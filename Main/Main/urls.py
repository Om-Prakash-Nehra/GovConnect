from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from accounts import views as accounts_views
from dashboard import views as dashboard_views
from ideas import views as ideas_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('register/', accounts_views.register_view, name='register'),
    path('login/', accounts_views.login_view, name='login'),
    path('logout/', accounts_views.logout_view, name='logout'),
    path('profile/', accounts_views.profile_view, name='profile'),
    
    path('', dashboard_views.redirect_after_login, name='home'),
    path('dashboard/', dashboard_views.redirect_after_login, name='dashboard_home'),
    path('dashboard/entrepreneur/', dashboard_views.entrepreneur_home, name='entrepreneur_home'),
    path('dashboard/government/', dashboard_views.government_home, name='government_home'),
    
    path('ideas/submit/', ideas_views.submit_idea, name='submit_idea'),
    path('ideas/my/', ideas_views.my_ideas, name='my_ideas'),
    path('ideas/review/', ideas_views.review_ideas, name='review_ideas'), 
    path('ideas/<int:pk>/', ideas_views.idea_detail, name='idea_detail'),
    path('ideas/<int:pk>/delete/', ideas_views.delete_idea, name='delete_idea'),
    path('ideas/<int:pk>/update-status/', ideas_views.update_idea_status, name='update_idea_status'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)