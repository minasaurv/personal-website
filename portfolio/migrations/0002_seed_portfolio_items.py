from django.db import migrations


def seed_projects(apps, schema_editor):
    PortfolioItem = apps.get_model("portfolio", "PortfolioItem")
    projects = [
        {
            "title": "Pet Simulator",
            "slug": "pet-simulator",
            "short_description": "A pet simulator economy Discord bot.",
            "featured_image": "portfolio/3.png",
            "github_url": "https://github.com/MinasaurV/PetSimulatorBot",
            "technologies": "Node.js, Eris",
            "category": "Discord Bot",
            "display_order": 30,
        },
        {
            "title": "NumberNamer",
            "slug": "number-namer",
            "short_description": "Generates names for large numbers (up to 10^30000) using the Conway-Guy system.",
            "featured_image": "portfolio/4.png",
            "project_url": "https://www.npmjs.com/package/numbernamer",
            "github_url": "https://github.com/MinasaurV/NumberNamer",
            "technologies": "Node.js, NPM Package",
            "category": "Package",
            "display_order": 40,
        },
        {
            "title": "Personal Website",
            "slug": "personal-website",
            "short_description": "My personal website built with React and Tailwind CSS to showcase my projects.",
            "featured_image": "portfolio/1.png",
            "project_url": "https://minasaur.com",
            "github_url": "https://github.com/MinasaurV/personal-website/",
            "technologies": "Vite, React, Tailwind CSS",
            "category": "Web Development",
            "featured": True,
            "display_order": 10,
        },
        {
            "title": "Tech2Gether",
            "slug": "tech2gether",
            "short_description": "The official website for Ozarks Tech's tech club, featuring events, announcements, and more.",
            "featured_image": "portfolio/2.png",
            "project_url": "https://tech2gether.com",
            "github_url": "https://github.com/MinasaurV/Tech2GetherReact",
            "technologies": "React, Tailwind CSS",
            "category": "Web Development",
            "featured": True,
            "display_order": 20,
        },
        {
            "title": "KapyKitchen",
            "slug": "kapykitchen",
            "short_description": "Capybara-themed recipe website built with Django.",
            "featured_image": "portfolio/5.png",
            "project_url": "https://recipes.minasaur.com/",
            "github_url": "https://github.com/MinasaurV/KapyKitchen",
            "technologies": "Python, Django, Redis, PostgreSQL",
            "category": "Web Development",
            "featured": True,
            "display_order": 50,
        },
    ]

    for project in projects:
        project.setdefault("featured", False)
        project.setdefault("full_description", "")
        project.setdefault("status", "published")
        PortfolioItem.objects.update_or_create(
            slug=project["slug"],
            defaults=project,
        )


def remove_projects(apps, schema_editor):
    PortfolioItem = apps.get_model("portfolio", "PortfolioItem")
    PortfolioItem.objects.filter(
        slug__in=[
            "pet-simulator",
            "number-namer",
            "personal-website",
            "tech2gether",
            "kapykitchen",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_projects, remove_projects),
    ]
