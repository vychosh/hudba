from django import forms
from .models import Hudebnik, Pisen


class HudebnikForm(forms.ModelForm):

  class Meta:
    model = Hudebnik
    fields = ['jmeno', 'zanr', 'rok_zalozeni', 'popis']


class PisenForm(forms.ModelForm):

  class Meta:
    model = Pisen
    fields = ['nazev', 'delka', 'rok_vydani']  # bez "hudebnik"

  def clean_delka(self):
    delka = self.cleaned_data.get('delka')
    if delka is not None and delka <= 0:
      raise forms.ValidationError('Délka musí být kladné číslo.')
    return delka

  def clean_rok_vydani(self):
    rok_vydani = self.cleaned_data.get('rok_vydani')
    from django.utils import timezone

    if rok_vydani and rok_vydani > timezone.now().year:
      raise forms.ValidationError('Rok vydání nesmí být v budoucnosti.')
    return rok_vydani