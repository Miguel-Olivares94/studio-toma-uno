from django.conf import settings
from django.shortcuts import redirect, render

from .forms import ClienteForm

PLANES_REMOTOS = [
    {"nombre": "Video suelto", "precio": "$25.000", "detalle": ["1 Reel o TikTok", "Editado con tu material", "Subtítulos y música"]},
    {"nombre": "Remoto 4", "precio": "$120.000", "mes": True, "detalle": ["4 videos al mes", "Ideas y guiones", "Texto y hashtags"]},
    {"nombre": "Remoto 8", "precio": "$220.000", "mes": True, "detalle": ["8 videos al mes", "Calendario de contenido", "Publicación programada"]},
]
PLANES_PRESENCIALES = [
    {"nombre": "Estándar", "precio": "$350.000", "mes": True, "destacado": True,
     "detalle": ["8 videos + 8 historias", "1 visita de grabación", "Calendario y publicación"]},
    {"nombre": "Completo", "precio": "$500.000", "mes": True,
     "detalle": ["12 videos + historias", "1–2 visitas de grabación", "Respuesta de mensajes", "Informe mensual"]},
]


def inicio(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/?enviado=1#contacto")
    else:
        form = ClienteForm()
    return render(request, "web/inicio.html", {
        "form": form,
        "enviado": request.GET.get("enviado") == "1",
        "remotos": PLANES_REMOTOS,
        "presenciales": PLANES_PRESENCIALES,
        "whatsapp": settings.WHATSAPP,
    })
