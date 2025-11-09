from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from ideas.models import Idea

@login_required
def redirect_after_login(request):
    user = request.user
    
    if user.is_superuser:
        return redirect('/admin/')
    elif user.is_government():  
        return redirect('government_home')  
    else:
        return redirect('entrepreneur_home')

@login_required
def entrepreneur_home(request):
    user_ideas = Idea.objects.filter(author=request.user)
    
    context = {
        'total_ideas': user_ideas.count(),
        'pending_count': user_ideas.filter(status='pending').count(),
        'approved_count': user_ideas.filter(status='approved').count(),
        'rejected_count': user_ideas.filter(status='rejected').count(),
        'recent_ideas': user_ideas.order_by('-created_at')[:5]
    }
    
    return render(request, 'dashboard/entrepreneur_dashboard.html', context)

@login_required
def government_home(request):
    all_ideas = Idea.objects.all()
    
    current_filter = request.GET.get('filter', 'all')
    
    if current_filter == 'pending':
        ideas_to_display = all_ideas.filter(status='pending').order_by('-created_at')
    elif current_filter == 'under_review':
        ideas_to_display = all_ideas.filter(status='under_review').order_by('-created_at')
    elif current_filter == 'approved':
        ideas_to_display = all_ideas.filter(status='approved').order_by('-created_at')
    else:
        ideas_to_display = all_ideas.order_by('-created_at')[:20]
    
    context = {
        'total_ideas': all_ideas.count(),
        'pending_ideas': all_ideas.filter(status='pending').count(),
        'under_review_ideas': all_ideas.filter(status='under_review').count(),
        'approved_ideas': all_ideas.filter(status='approved').count(),
        'current_filter': current_filter,  
        'ideas_to_display': ideas_to_display,  
        'recent_ideas': all_ideas.order_by('-created_at')[:6]
    }
    
    return render(request, 'dashboard/government_dashboard.html', context)