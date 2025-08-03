from django.db import models

# Create your models here.


class CourtCase(models.Model):
    case_number = models.CharField(max_length=100)
    petitioner = models.CharField(max_length=200)
    respondent = models.CharField(max_length=200)
    court_name = models.CharField(max_length=200)
    filing_date = models.DateField() 
    status = models.CharField(max_length=100, default='Pending')

    case_type = models.CharField(max_length=100, default='Civil')  
    case_year = models.IntegerField(default=2025)
    next_hearing_date = models.DateField(null=True, blank=True)
    pdf_link = models.URLField(null=True, blank=True)

    def __str__(self):
       return f"{self.case_type} Case - {self.case_number} ({self.case_year})"

class ScrapLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    added_count = models.PositiveIntegerField()
    skipped_count = models.PositiveIntegerField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Scraped on {self.timestamp.strftime('%Y-%m-%d %H:%M')} - Added: {self.added_count}, Skipped: {self.skipped_count}"

