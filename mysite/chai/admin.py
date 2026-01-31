from django.contrib import admin
from .models import Chai_Variety, ChaiReview, Store, ChaiCertificates
# Register your models here.
class ChaiReviewInLine(admin.TabularInline):
    model=ChaiReview
    extra=2



class ChaiVarietyAdmin(admin.ModelAdmin):
    list_display=('name','type','date_added')
    inlines=[ChaiReviewInLine]

class StoreAdmin(admin.ModelAdmin):
    list_display=('name', 'location')
    filter_horizontal=('chai_varities',)

class ChaiCertificateAdmin(admin.ModelAdmin):
    list_display=('chai', 'certificate_numbers')

admin.site.register(Chai_Variety, ChaiVarietyAdmin)
admin.site.register(Store,StoreAdmin)
admin.site.register(ChaiCertificates,ChaiCertificateAdmin)
