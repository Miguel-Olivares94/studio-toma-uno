from django.db import models


class Cliente(models.Model):
    """Persona o negocio que pidió cotización desde la página."""

    PLANES = [
        ("suelto", "Video suelto"),
        ("remoto4", "Remoto 4 videos"),
        ("remoto8", "Remoto 8 videos"),
        ("estandar", "Presencial Estándar"),
        ("completo", "Presencial Completo"),
        ("nose", "No sé todavía"),
    ]
    ESTADOS = [
        ("nuevo", "Nuevo"),
        ("contactado", "Contactado"),
        ("cotizado", "Cotizado"),
        ("cliente", "Cliente activo"),
        ("perdido", "No siguió"),
    ]

    nombre = models.CharField(max_length=120)
    negocio = models.CharField(max_length=150, blank=True)
    whatsapp = models.CharField(max_length=30)
    ciudad = models.CharField(max_length=80, blank=True)
    instagram = models.CharField("Instagram del negocio", max_length=100, blank=True)
    plan = models.CharField(max_length=20, choices=PLANES, default="nose")
    mensaje = models.TextField("¿Qué te gustaría mostrar?", blank=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="nuevo")
    notas = models.TextField(blank=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):
        return f"{self.nombre} – {self.negocio or 'sin negocio'}"
