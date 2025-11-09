from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages
from django.urls import reverse
from .models import Idea
from .forms import IdeaForm, IdeaCommentForm


@login_required
def submit_idea(request):
    """Submit new idea (entrepreneurs only)"""
    # Prevent government users from submitting ideas
    if request.user.is_government():
        messages.error(request, "Government officials cannot submit ideas. Please use your entrepreneur account.")
        return redirect('government_home')
    
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save(commit=False)
            idea.author = request.user
            idea.status = 'pending'
            idea.save()
            messages.success(request, 'Idea submitted successfully!')
            return redirect('my_ideas')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = IdeaForm()
    
    return render(request, 'ideas/submit_idea.html', {'form': form})


@login_required
def my_ideas(request):
    """View user's own ideas"""
    ideas = Idea.objects.filter(author=request.user)
    status_counts = {
        'total': ideas.count(),
        'pending': ideas.filter(status='pending').count(),
        'under_review': ideas.filter(status='under_review').count(),
        'approved': ideas.filter(status='approved').count(),
        'rejected': ideas.filter(status='rejected').count(),
    }
    
    return render(request, 'ideas/my_ideas.html', {
        'ideas': ideas,
        'status_counts': status_counts
    })


@login_required
def delete_idea(request, pk):
    """Delete an idea (only by author)"""
    idea = get_object_or_404(Idea, pk=pk)
    
    if idea.author != request.user:
        messages.error(request, 'You can only delete your own ideas.')
        return redirect('my_ideas')
    
    if request.method == 'POST':
        idea_title = idea.title
        idea.delete()
        messages.success(request, f'Idea "{idea_title}" has been deleted successfully.')
        return redirect('my_ideas')
    
    return render(request, 'ideas/confirm_delete.html', {'idea': idea})


@login_required
def review_ideas(request):
    """Government officials review all ideas"""
    # Only government officials can access this page
    if not request.user.is_government():
        messages.error(request, "You don't have permission to access this page.")
        return redirect('entrepreneur_home')
    
    all_ideas = Idea.objects.all().order_by('-created_at')
    
    # Get filter from URL parameter
    current_filter = request.GET.get('filter', 'all')
    
    # Filter ideas based on URL parameter
    if current_filter == 'pending':
        ideas_to_display = all_ideas.filter(status='pending')
    elif current_filter == 'under_review':
        ideas_to_display = all_ideas.filter(status='under_review')
    elif current_filter == 'approved':
        ideas_to_display = all_ideas.filter(status='approved')
    elif current_filter == 'rejected':
        ideas_to_display = all_ideas.filter(status='rejected')
    else:
        ideas_to_display = all_ideas
    
    context = {
        'total_ideas': all_ideas.count(),
        'pending_ideas': all_ideas.filter(status='pending').count(),
        'under_review_ideas': all_ideas.filter(status='under_review').count(),
        'approved_ideas': all_ideas.filter(status='approved').count(),
        'rejected_ideas': all_ideas.filter(status='rejected').count(),
        'current_filter': current_filter,
        'ideas_to_display': ideas_to_display,
    }
    
    return render(request, 'ideas/review_ideas.html', context)


@login_required
def update_idea_status(request, pk):
    """Update idea status (for government users)"""
    idea = get_object_or_404(Idea, pk=pk)
    
    # Only government users can update status
    if not request.user.is_government():
        messages.error(request, "You don't have permission to update idea status.")
        return redirect('review_ideas')
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        current_filter = request.POST.get('current_filter', 'all')
        
        if new_status in ['pending', 'under_review', 'approved', 'rejected']:
            old_status_display = idea.get_status_display()
            idea.status = new_status
            idea.save()
            new_status_display = idea.get_status_display()
            messages.success(request, f'Idea "{idea.title}" status updated from {old_status_display} to {new_status_display}')
        else:
            messages.error(request, 'Invalid status')
        
        # Redirect back to the same filter view
        return redirect(f"{reverse('review_ideas')}?filter={current_filter}")
    
    # If not POST, redirect to review ideas
    return redirect('review_ideas')


def _user_can_view_idea(user, idea):
    """Check if user can view a specific idea"""
    if user.is_superuser:
        return True
    if user.is_government():
        return True
    if idea.author == user:
        return True
    return False


@login_required
def idea_detail(request, pk):
    """View idea details"""
    idea = get_object_or_404(Idea, pk=pk)
    
    if not _user_can_view_idea(request.user, idea):
        return HttpResponseForbidden("You don't have permission to view this idea.")

    if request.method == 'POST':
        form = IdeaCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.idea = idea
            comment.save()
            messages.success(request, 'Comment added successfully.')
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaCommentForm()
    
    comments = idea.comments.all()
    return render(request, 'ideas/idea_detail.html', {
        'idea': idea, 
        'comments': comments, 
        'form': form
    })