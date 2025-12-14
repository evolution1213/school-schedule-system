from django.core.management.base import BaseCommand
from core.models import Teacher, Subject

class Command(BaseCommand):
    help = "Add a teacher"

    def handle(self, *args, **options):
        first = input("First name: ").strip()
        last = input("Last name: ").strip()
        subj_name = input("Subject name: ").strip()

        if not (first and last and subj_name):
            self.stderr.write("First name, last name and subject are required.")
            return

        try:
            subject = Subject.objects.get(name=subj_name)
        except Subject.DoesNotExist:
            self.stderr.write(f"Subject '{subj_name}' does not exist. Create it first.")
            return

        teacher, created = Teacher.objects.get_or_create(
            first_name=first, last_name=last, subject=subject
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f"Teacher {first} {last} created for subject {subject}."))
        else:
            self.stdout.write(self.style.WARNING("Teacher already exists."))
