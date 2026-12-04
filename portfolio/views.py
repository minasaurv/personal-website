import json
from datetime import UTC, datetime
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.core.cache import cache
from django.shortcuts import render

from .models import Badge, PortfolioItem, TodoItem
from .skills import SKILL_GROUPS


def get_github_activity():
    activity = cache.get("github_activity")
    if activity is not None:
        return activity, None

    request = Request(
        "https://api.github.com/users/MinasaurV/events/public",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "minasaur-django",
        },
    )
    try:
        with urlopen(request, timeout=5) as response:
            data = json.load(response)[:5]
    except (HTTPError, URLError, TimeoutError, OSError, json.JSONDecodeError):
        return [], "Unable to fetch GitHub activity."

    now = datetime.now(UTC)
    activity = []
    for event in data:
        created = datetime.fromisoformat(event["created_at"])
        seconds = max(0, int((now - created).total_seconds()))
        if seconds >= 31536000:
            relative = f"{seconds // 31536000} years ago"
        elif seconds >= 2592000:
            relative = f"{seconds // 2592000} months ago"
        elif seconds >= 86400:
            relative = f"{seconds // 86400} days ago"
        elif seconds >= 3600:
            relative = f"{seconds // 3600} hours ago"
        elif seconds >= 60:
            relative = f"{seconds // 60} minutes ago"
        else:
            relative = "just now"

        activity.append(
            {
                "id": event["id"],
                "type": event["type"].replace("Event", ""),
                "repo_name": event["repo"]["name"],
                "repo_url": f"https://github.com/{event['repo']['name']}",
                "relative": relative,
            }
        )

    cache.set("github_activity", activity, 600)
    return activity, None


def home(request):
    projects = (
        PortfolioItem.objects.filter(status=PortfolioItem.Status.PUBLISHED)
        .filter(featured=True)
        .order_by("display_order", "-date_completed", "title")[:3]
    )
    if not projects:
        projects = PortfolioItem.objects.filter(
            status=PortfolioItem.Status.PUBLISHED
        ).order_by("display_order", "-date_completed", "title")[:3]

    github_activity, github_error = get_github_activity()
    return render(
        request,
        "home.html",
        {
            "projects": projects,
            "badges": Badge.objects.filter(is_active=True),
            "skill_groups": SKILL_GROUPS,
            "github_activity": github_activity,
            "github_error": github_error,
            "todo_items": TodoItem.objects.filter(
                show_on_chalkboard=True,
            )[:8],
        },
    )


def projects(request):
    items = list(PortfolioItem.objects.filter(status=PortfolioItem.Status.PUBLISHED))
    categories = list(dict.fromkeys(item.category for item in items if item.category))
    return render(
        request,
        "projects.html",
        {"projects": items, "categories": categories},
    )
