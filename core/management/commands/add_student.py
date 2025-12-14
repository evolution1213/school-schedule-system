from django.core.management.base import BaseCommand
from core.models import Student, SchoolClass

class Command(BaseCommand):
    help = "Add a student"

    def handle(self, *args, **options):
        first = input("First name: ").strip()
        last = input("Last name: ").strip()
        class_name = input("Class name (e.g. 5-A): ").strip()

        if not (first and last and class_name):
            self.stderr.write("First name, last name and class name are required.")
            return

        try:
            school_class = SchoolClass.objects.get(name=class_name)
        except SchoolClass.DoesNotExist:
            self.stderr.write(f"Class '{class_name}' does not exist. Create it first.")
            return

        student, created = Student.objects.get_or_create(first_name=first, last_name=last, school_class=school_class)
        if created:
            self.stdout.write(self.style.SUCCESS(f"Student {first} {last} added to {school_class}."))
        else:
            self.stdout.write(self.style.WARNING("Student already exists in that class."))
