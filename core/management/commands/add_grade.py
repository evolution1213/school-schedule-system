from django.core.management.base import BaseCommand
from core.models import Grade, Student, Subject
from datetime import datetime

class Command(BaseCommand):
    help = "Add a grade"

    def handle(self, *args, **options):
        student_first = input("Student first name: ").strip()
        student_last = input("Student last name: ").strip()
        subj_name = input("Subject name: ").strip()
        value = input("Grade value (e.g. 4 or 4.5): ").strip()
        date_str = input("Date (YYYY-MM-DD) or leave empty for today: ").strip()

        try:
            student = Student.objects.get(first_name=student_first, last_name=student_last)
        except Student.DoesNotExist:
            self.stderr.write("Student not found.")
            return

        try:
            subject = Subject.objects.get(name=subj_name)
        except Subject.DoesNotExist:
            self.stderr.write("Subject not found.")
            return

        try:
            val = float(value)
        except ValueError:
            self.stderr.write("Invalid grade value.")
            return

        if date_str:
            try:
                date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except Exception:
                self.stderr.write("Invalid date format.")
                return
        else:
            date = datetime.today().date()

        grade = Grade.objects.create(student=student, subject=subject, value=val, date=date)
        self.stdout.write(self.style.SUCCESS(f"Grade {val} for {student} in {subject} on {date} created."))
