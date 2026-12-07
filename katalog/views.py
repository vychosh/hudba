from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from .forms import HudebnikForm, PisenForm
from .models import Hudebnik, Pisen


# --- CRUD HUDEBNÍKŮ ---


def hudebnik_seznam(request):
  # Načtení počtu písní jedním dotazem pomocí annotate
  hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count('pisne'))
  return render(
      request, 'katalog/hudebnik_seznam.html', {'hudebnici': hudebnici}
  )


def hudebnik_detail(request, pk):
  hudebnik = get_object_or_404(Hudebnik, pk=pk)
  return render(request, 'katalog/hudebnik_detail.html', {'hudebnik': hudebnik})


def hudebnik_novy(request):
  if request.method == 'POST':
    form = HudebnikForm(request.POST)
    if form.is_valid():
      hudebnik = form.save()
      return redirect('hudebnik_detail', pk=hudebnik.pk)
  else:
    form = HudebnikForm()
  return render(request, 'katalog/hudebnik_form.html', {'form': form})


def hudebnik_upravit(request, pk):
  hudebnik = get_object_or_404(Hudebnik, pk=pk)
  if request.method == 'POST':
    form = HudebnikForm(request.POST, instance=hudebnik)
    if form.is_valid():
      form.save()
      return redirect('hudebnik_detail', pk=hudebnik.pk)
  else:
    form = HudebnikForm(instance=hudebnik)
  return render(
      request,
      'katalog/hudebnik_form.html',
      {'form': form, 'hudebnik': hudebnik},
  )


def hudebnik_smazat(request, pk):
  hudebnik = get_object_or_404(Hudebnik, pk=pk)
  if request.method == 'POST':
    hudebnik.delete()
    return redirect('hudebnik_seznam')
  return render(request, 'katalog/hudebnik_smazat.html', {'hudebnik': hudebnik})


# --- CRUD PÍSNÍ ---


def pisen_nova(request, hudebnik_id):
  hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
  if request.method == 'POST':
    form = PisenForm(request.POST)
    if form.is_valid():
      pisen = form.save(commit=False)
      pisen.hudebnik = hudebnik
      pisen.save()
      return redirect('hudebnik_detail', pk=hudebnik.pk)
  else:
    form = PisenForm()
  return render(
      request, 'katalog/pisen_form.html', {'form': form, 'hudebnik': hudebnik}
  )


def pisen_upravit(request, hudebnik_id, pk):
  # Ochrana vazby – píseň musí patřit danému hudebníkovi
  pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
  if request.method == 'POST':
    form = PisenForm(request.POST, instance=pisen)
    if form.is_valid():
      form.save()
      return redirect('hudebnik_detail', pk=hudebnik_id)
  else:
    form = PisenForm(instance=pisen)
  return render(
      request,
      'katalog/pisen_form.html',
      {'form': form, 'hudebnik': pisen.hudebnik, 'pisen': pisen},
  )


def pisen_smazat(request, hudebnik_id, pk):
  pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
  if request.method == 'POST':
    pisen.delete()
    return redirect('hudebnik_detail', pk=hudebnik_id)
  return render(
      request,
      'katalog/pisen_smazat.html',
      {'pisen': pisen, 'hudebnik': pisen.hudebnik},
  )