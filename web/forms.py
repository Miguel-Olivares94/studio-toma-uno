from django import forms

from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "negocio", "whatsapp", "ciudad", "instagram", "plan", "mensaje"]
        widgets = {
            "nombre": forms.TextInput(attrs={"placeholder": "Tu nombre"}),
            "negocio": forms.TextInput(attrs={"placeholder": "Nombre de tu negocio"}),
            "whatsapp": forms.TextInput(attrs={"placeholder": "+56 9 1234 5678"}),
            "ciudad": forms.TextInput(attrs={"placeholder": "La Ligua, Viña, Santiago..."}),
            "instagram": forms.TextInput(attrs={"placeholder": "@tunegocio"}),
            "mensaje": forms.Textarea(attrs={"rows": 3, "placeholder": "Ej: quiero mostrar mis productos y promociones"}),
        }
