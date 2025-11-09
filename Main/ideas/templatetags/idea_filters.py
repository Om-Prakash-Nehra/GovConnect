from django import template

register = template.Library()

@register.filter
def filter_status(ideas, status):
    return [idea for idea in ideas if idea.status == status]