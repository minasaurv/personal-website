from django import template

from portfolio.models import TodoItem

register = template.Library()


@register.simple_tag
def todo_items(limit=8):
    return TodoItem.objects.all()[:limit]
