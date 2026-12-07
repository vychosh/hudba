from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class Hudebnik(models.Model):
  jmeno = models.CharField(
      max_length=100, verbose_name='Jméno / Název kapely'
  )
  zanr = models.CharField(max_length=50, verbose_name='Hlavní žánr')
  rok_zalozeni = models.IntegerField(verbose_name='Rok začátku kariéry')
  popis = models.TextField(blank=True, null=True, verbose_name='Popis')

  class Meta:
    ordering = ['jmeno']
    verbose_name = 'Hudebník'
    verbose_name_plural = 'Hudebníci'

  def __str__(self):
    return self.jmeno


class Pisen(models.Model):
  nazev = models.CharField(max_length=100, verbose_name='Název písně')
  delka = models.PositiveIntegerField(verbose_name='Délka (v sekundách)')
  rok_vydani = models.IntegerField(verbose_name='Rok vydání')
  hudebnik = models.ForeignKey(
      Hudebnik,
      on_delete=models.CASCADE,
      related_name='pisne',
      verbose_name='Hudebník',
  )

  class Meta:
    ordering = ['nazev']
    verbose_name = 'Píseň'
    verbose_name_plural = 'Písně'

  def __str__(self):
    return self.nazev

  def delka_mmss_k7(self):
    """Převede délku v sekundách na formát m:ss podle zadání."""
    minuty = self.delka // 60
    sekundy = self.delka % 60
    return f'{minuty}:{sekundy:02d}'

  def clean(self):
    super().clean()
    # Validace: rok vydání nesmí být v budoucnosti
    aktualni_rok = timezone.now().year
    if self.rok_vydani and self.rok_vydani > aktualni_rok:
      raise ValidationError(
          {'rok_vydani': 'Rok vydání nesmí být v budoucnosti.'}
      )