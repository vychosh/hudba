from django import forms
from .models import Hudebnik, Pisen
from django.utils import timezone


class HudebnikForm(forms.ModelForm):

  class Meta:
    model = Hudebnik
    fields = ['jmeno', 'zanr', 'rok_zalozeni', 'popis']

  def clean_rok_zalozeni(self):
    rok_zalozeni = self.cleaned_data.get('rok_zalozeni')
    

    if rok_zalozeni is not None and rok_zalozeni < 0:
      raise forms.ValidationError('Rok začátku kariéry nesmí být záporný.')
    if rok_zalozeni is not None and rok_zalozeni > timezone.now().year:
      raise forms.ValidationError('Rok začátku kariéry nesmí být v budoucnosti.')
    return rok_zalozeni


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

    if rok_vydani and rok_vydani > timezone.now().year:
      raise forms.ValidationError('Rok vydání nesmí být v budoucnosti.')
    return rok_vydani