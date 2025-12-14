from django.core.management.base import BaseCommand
from core.models import Schedule, Subject, SchoolClass, Teacher
from datetime import datetime

class Command(BaseCommand):
    help = "Add a schedule entry (lesson)"

    def handle(self, *args, **options):
        day = input("Day of week (1=Mon .. 7=Sun): ").strip()
        start = input("Start time (HH:MM): ").strip()
        end = input("End time (optional HH:MM): ").strip()
        subj_name = input("Subject name: ").strip()
        class_name = input("Class name (e.g. 5-A): ").strip()
        teacher_first = input("Teacher first name: ").strip()
        teacher_last = input("Teacher last name: ").strip()

        # basic validation
        try:
            day_i = int(day)
            if day_i < 1 or day_i > 7:
                raise ValueError
        except ValueError:
            self.stderr.write("Day must be integer 1..7")
            return

        try:
            start_t = datetime.strptime(start, "%H:%M").time()
        except Exception:
            self.stderr.write("Start time must be HH:MM")
            return

        end_t = None
        if end:
            try:
                end_t = datetime.strptime(end, "%H:%M").time()
            except Exception:
                self.stderr.write("End time must be HH:MM")
                return

        try:
            subject = Subject.objects.get(name=subj_name)
        except Subject.DoesNotExist:
            self.stderr.write(f"Subject '{subj_name}' not found.")
            return

        try:
            school_class = SchoolClass.objects.get(name=class_name)
        except SchoolClass.DoesNotExist:
            self.stderr.write(f"Class '{class_name}' not found.")
            return

        try:
            teacher = Teacher.objects.get(first_name=teacher_first, last_name=teacher_last, subject=subject)
        except Teacher.DoesNotExist:
            self.stderr.write("Teacher not found for given name and subject.")
            return

        sched, created = Schedule.objects.get_or_create(
            day_of_week=day_i,
            start_time=start_t,
            subject=subject,
            school_class=school_class,
            defaults={'end_time': end_t, 'teacher': teacher}
        )
        if created:
            self.stdout.write(self.style.SUCCESS("Schedule entry created."))
        else:
            self.stdout.write(self.style.WARNING("Similar schedule entry already exists."))
