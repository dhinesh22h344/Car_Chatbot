from django.db import models


class Car(models.Model):
    FUEL_CHOICES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('electric', 'Electric'),
        ('cng', 'CNG'),
        ('hybrid', 'Hybrid'),
    ]

    car_number = models.CharField(max_length=20, unique=True, help_text='e.g. TN09AB1234')
    owner_name = models.CharField(max_length=150)
    model_name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    registration_year = models.IntegerField()
    insurance_expiry = models.DateField(null=True, blank=True)
    pollution_expiry = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['car_number']

    def __str__(self):
        return f'{self.car_number} — {self.owner_name} ({self.model_name})'


class CarIssue(models.Model):
    issue_name = models.CharField(max_length=200)
    symptoms = models.TextField(help_text='Comma-separated list of symptoms')
    possible_causes = models.TextField()
    solutions = models.TextField()
    # keywords drive intent matching — e.g. "overheat,temperature,hot"
    keywords = models.TextField(help_text='Comma-separated keywords for matching')

    class Meta:
        ordering = ['issue_name']

    def __str__(self):
        return self.issue_name

    def keyword_list(self):
        return [k.strip().lower() for k in self.keywords.split(',') if k.strip()]


class MaintenanceTip(models.Model):
    topic = models.CharField(max_length=200)
    answer = models.TextField()
    keywords = models.TextField(help_text='Comma-separated keywords for matching')

    class Meta:
        ordering = ['topic']

    def __str__(self):
        return self.topic

    def keyword_list(self):
        return [k.strip().lower() for k in self.keywords.split(',') if k.strip()]


class WarningLight(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low — monitor it'),
        ('medium', 'Medium — service soon'),
        ('high', 'High — stop driving'),
    ]

    light_name = models.CharField(max_length=200)
    meaning = models.TextField()
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    recommended_action = models.TextField()
    keywords = models.TextField(help_text='Comma-separated keywords for matching')

    class Meta:
        ordering = ['light_name']

    def __str__(self):
        return f'{self.light_name} ({self.get_severity_display()})'

    def keyword_list(self):
        return [k.strip().lower() for k in self.keywords.split(',') if k.strip()]


class ServiceHistory(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='service_history')
    service_date = models.DateField()
    notes = models.TextField(blank=True)
    next_service_due = models.DateField(null=True, blank=True)
    odometer_reading = models.IntegerField(null=True, blank=True, help_text='km at time of service')

    class Meta:
        ordering = ['-service_date']

    def __str__(self):
        return f'{self.car.car_number} — serviced on {self.service_date}'
