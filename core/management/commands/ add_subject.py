from django.core.management.base import BaseCommand
from core.models import Subject

class Command(BaseCommand):
    help = "Add a subject"

    def handle(self, *args, **options):
        name = input("Subject name: ").strip()
        description = input("Description (optional): ").strip()
        if not name:
            self.stderr.write("Name is required.")
            return
        obj, created = Subject.objects.get_or_create(name=name, defaults={'description': description})
        if created:
            self.stdout.write(self.style.SUCCESS(f"Subject '{name}' created."))
        else:
            self.stdout.write(self.style.WARNING(f"Subject '{name}' already exists."))
