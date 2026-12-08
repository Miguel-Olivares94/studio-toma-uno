from django.contrib import admin

from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "negocio", "whatsapp", "ciudad", "plan", "estado", "creado")
    list_filter = ("estado", "plan", "ciudad")
    list_editable = ("estado",)
    search_fields = ("nombre", "negocio", "whatsapp", "instagram")


admin.site.site_header = "Studio Toma Uno"
admin.site.site_title = "Studio Toma Uno"
admin.site.index_title = "Clientes y cotizaciones"
