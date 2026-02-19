from django.db import models


# Create your models here.

class Pelicula(models.Model):
    """
    Modelo que representa una película en el cine.
    """
    titulo = models.CharField(
        max_length=200,
        verbose_name="Título",
        help_text="Ingrese el título completo de la película"
    )

    genero = models.CharField(
        max_length=100,
        verbose_name="Género",
        help_text="Ej: Acción, Drama, Comedia, Terror, Ciencia Ficción"
    )

    clasificacion = models.CharField(
        max_length=10,
        verbose_name="Clasificación",
        help_text="Ej: PG-13, R, G, PG, NC-17"
    )

    duracion_min = models.PositiveIntegerField(
        verbose_name="Duración (minutos)",
        help_text="Duración en minutos"
    )

    class Meta:
        verbose_name = "Película"
        verbose_name_plural = "Películas"
        ordering = ['titulo']  # Ordenamiento por defecto
        db_table = 'peliculas'  # Nombre de la tabla en la base de datos

    def __str__(self):
        """
        Representación en string del objeto.
        Útil para el panel de administración.
        """
        return f"{self.titulo} ({self.clasificacion}) - {self.duracion_min} min"

    def save(self, *args, **kwargs):
        """
        Sobrescribimos el método save para limpiar espacios en blanco
        y estandarizar el formato del título.
        """
        # Eliminar espacios extras al inicio y final
        self.titulo = self.titulo.strip().title() if self.titulo else self.titulo
        self.genero = self.genero.strip().capitalize() if self.genero else self.genero
        self.clasificacion = self.clasificacion.strip().upper() if self.clasificacion else self.clasificacion

        super().save(*args, **kwargs)