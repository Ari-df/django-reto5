from django.contrib import admin
from .models import Categoria, Producto, Cliente

# Acción personalizada (requerida por la tarea)
def incrementar_stock(modeladmin, request, queryset):
    for producto in queryset:
        producto.stock += 20
        producto.save()
    modeladmin.message_user(request, f"Stock incrementado en 20 unidades para {queryset.count()} producto(s)")
incrementar_stock.short_description = "Incrementar stock en 20 unidades"

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock')
    actions = [incrementar_stock]

# Cliente registrado de forma simple
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'dni', 'email')

admin.site.register(Categoria)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Cliente, ClienteAdmin)
