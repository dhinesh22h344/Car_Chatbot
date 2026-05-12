from django.contrib import admin
from .models import Car, CarIssue, MaintenanceTip, WarningLight, ServiceHistory


class ServiceHistoryInline(admin.TabularInline):
    model = ServiceHistory
    extra = 1
    fields = ['service_date', 'odometer_reading', 'notes', 'next_service_due']


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['car_number', 'owner_name', 'brand', 'model_name', 'fuel_type',
                    'registration_year', 'insurance_expiry', 'pollution_expiry']
    search_fields = ['car_number', 'owner_name', 'brand', 'model_name']
    list_filter = ['fuel_type', 'registration_year', 'brand']
    ordering = ['car_number']
    inlines = [ServiceHistoryInline]


@admin.register(CarIssue)
class CarIssueAdmin(admin.ModelAdmin):
    list_display = ['issue_name', 'short_keywords']
    search_fields = ['issue_name', 'symptoms', 'keywords']
    ordering = ['issue_name']

    def short_keywords(self, obj):
        return obj.keywords[:60] + '...' if len(obj.keywords) > 60 else obj.keywords
    short_keywords.short_description = 'Keywords'


@admin.register(MaintenanceTip)
class MaintenanceTipAdmin(admin.ModelAdmin):
    list_display = ['topic', 'short_answer']
    search_fields = ['topic', 'answer', 'keywords']
    ordering = ['topic']

    def short_answer(self, obj):
        return obj.answer[:80] + '...' if len(obj.answer) > 80 else obj.answer
    short_answer.short_description = 'Answer Preview'


@admin.register(WarningLight)
class WarningLightAdmin(admin.ModelAdmin):
    list_display = ['light_name', 'severity', 'short_meaning']
    list_filter = ['severity']
    search_fields = ['light_name', 'meaning', 'keywords']
    ordering = ['severity', 'light_name']

    def short_meaning(self, obj):
        return obj.meaning[:80] + '...' if len(obj.meaning) > 80 else obj.meaning
    short_meaning.short_description = 'Meaning'


@admin.register(ServiceHistory)
class ServiceHistoryAdmin(admin.ModelAdmin):
    list_display = ['car', 'service_date', 'odometer_reading', 'next_service_due']
    search_fields = ['car__car_number', 'car__owner_name', 'notes']
    list_filter = ['service_date']
    ordering = ['-service_date']


admin.site.site_header = 'Car Assistant Admin'
admin.site.site_title = 'Car Assistant'
admin.site.index_title = 'AI Car Assistant — Control Panel'
