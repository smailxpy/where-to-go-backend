from django.contrib import admin
from .models import Place, PlaceImage
from django.utils.html import format_html

class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 1
    fields = ('preview','image','caption','order')
    readonly_fields = ('preview',)
    def preview(self, obj):
        if obj.pk:
            return format_html('<img src="{}" style="height:80px;"/>', obj.image.url)
        return ''
    preview.short_description = 'Preview'

@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('title','place_id','lat','lng','created_at')
    search_fields = ('title','place_id','description_short','description_long')
    inlines = (PlaceImageInline,)
    prepopulated_fields = {'place_id': ('title',)}
