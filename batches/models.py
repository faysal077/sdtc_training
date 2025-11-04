# batches/models.py
from django.db import models
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from courses.models import Course
from centers.models import Center

class Batch(models.Model):
    id = models.AutoField(primary_key=True)
    Center_id = models.ForeignKey(Center, on_delete=models.CASCADE)
    Course_id = models.ForeignKey(Course, on_delete=models.CASCADE)
    Fiscal_year = models.CharField(max_length=9, blank=True)  # e.g., "2025-2026"
    Participant_target = models.IntegerField()
    Course_target = models.IntegerField()
    Proposed_start_date = models.DateField(null=True, blank=True)
    Proposed_end_date = models.DateField(null=True, blank=True)
    Actual_start_date = models.DateField(null=True, blank=True)
    Actual_end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "Batch_table"

    def __str__(self):
        return f"{self.Course_id.Course_name} - Batch {self.id}"

# ✅ Automatically update Course.Batch_number whenever Batch is created/deleted
@receiver(post_save, sender=Batch)
def update_course_batch_count_on_create(sender, instance, **kwargs):
    course = instance.Course_id
    course.Batch_number = Batch.objects.filter(Course_id=course).count()
    course.save()

@receiver(post_delete, sender=Batch)
def update_course_batch_count_on_delete(sender, instance, **kwargs):
    course = instance.Course_id
    course.Batch_number = Batch.objects.filter(Course_id=course).count()
    course.save()
