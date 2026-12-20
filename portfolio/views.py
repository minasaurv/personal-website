import re
from datetime import date
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.core.cache import cache
from django.shortcuts import render

from .models import Badge, PortfolioItem, TodoItem

GITHUB_USERNAME = "MinasaurV"
GITHUB_CACHE_KEY = "github_contributions"

TOTAL_RE = re.compile(r'id="js-contribution-activity-description"[^>]*>\s*([\d,]+)')
DAY_RE = re.compile(
    r'<td\b[^>]*?data-date="(\d{4}-\d{2}-\d{2})"[^>]*?'
    r'id="(contribution-day-component-[\d-]+)"[^>]*?data-level="(\d)"'
)
TOOLTIP_RE = re.compile(r'<tool-tip\b[^>]*?for="([^"]+)"[^>]*>([^<]*)</tool-tip>')


def parse_github_contributions(html):
    labels = {key: text.strip() for key, text in TOOLTIP_RE.findall(html)}
    days = sorted(
        (
            {
                "date": date.fromisoformat(day),
                "level": int(level),
                "label": labels.get(day_id, ""),
            }
            for day, day_id, level in DAY_RE.findall(html)
        ),
        key=lambda item: item["date"],
    )
    if not days:
        return None

    # Weeks start on Sunday; pad the first week so rows line up with weekdays.
    weeks = []
    week = [None] * ((days[0]["date"].weekday() + 1) % 7)
    for day in days:
        week.append(day)
        if len(week) == 7:
            weeks.append(week)
            week = []
    if week:
        weeks.append(week + [None] * (7 - len(week)))

    total = TOTAL_RE.search(html)
    return {
        "weeks": weeks,
        "total": total.group(1) if total else None,
    }


def get_github_contributions():
    contributions = cache.get(GITHUB_CACHE_KEY)
    if contributions is not None:
        return contributions, None

    request = Request(
        f"https://github.com/users/{GITHUB_USERNAME}/contributions",
        headers={"User-Agent": "minasaur-django"},
    )
    try:
        with urlopen(request, timeout=5) as response:
            html = response.read().decode("utf-8")
    except (HTTPError, URLError, TimeoutError, OSError, UnicodeDecodeError):
        return None, "Unable to fetch GitHub contributions."

    contributions = parse_github_contributions(html)
    if contributions is None:
        return None, "Unable to read GitHub contributions."

    cache.set(GITHUB_CACHE_KEY, contributions, 3600)
    return contributions, None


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

    github_contributions, github_error = get_github_contributions()
    return render(
        request,
        "home.html",
        {
            "projects": projects,
            "badges": Badge.objects.filter(is_active=True),
            "github_contributions": github_contributions,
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
