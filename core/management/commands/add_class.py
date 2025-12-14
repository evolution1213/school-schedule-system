from django.core.management.base import BaseCommand
from core.models import SchoolClass

class Command(BaseCommand):
    help = "Add a school class"

    def handle(self, *args, **options):
        name = input("Class name (e.g. 5-A): ").strip()
        year = input("Year (e.g. 2025): ").strip()
        if not name or not year:
            self.stderr.write("Name and year are required.")
            return
        try:
            year_i = int(year)
        except ValueError:
            self.stderr.write("Year must be an integer.")
            return

        obj, created = SchoolClass.objects.get_or_create(name=name, defaults={'year': year_i})
        if created:
            self.stdout.write(self.style.SUCCESS(f"Class '{name}' created (year {year_i})."))
        else:
            self.stdout.write(self.style.WARNING(f"Class '{name}' already exists."))
