import atlasopenmagic as atom
import uproot

releases = atom.available_releases()
print("Dostępne wydania:", releases)

# Wybieramy wydanie edukacyjne 13 TeV (zwykle '2025e-13tev-beta' lub nowsze z listy powyżej)
# Jeśli poniższa nazwa wywoła błąd, podmień ją na odpowiadające wydanie 13 TeV z wypisanej listy
release_name = "2025e-13tev-beta"
if isinstance(releases, dict) and release_name not in releases:
    # Automatyczny fallback: wypiszemy klucze i zatrzymamy się, żebyś wybrał właściwe
    print("Nie znaleziono", release_name, "- wybierz jedną z nazw powyżej.")
    raise SystemExit

atom.set_release(release_name)

# 2. Pobierz adresy URL do plików z danymi dla skimu 'exactly4lep' (dokładnie 4 leptony)
data_urls = atom.get_urls("data", skim="exactly4lep", protocol="https", cache=True)
print(f"\nZnaleziono {len(data_urls)} plików z realnymi danymi.")
print("Pierwszy plik:", data_urls[0])

# 3. Otwórz pierwszy plik .root przez uproot (strumieniowo, bez ręcznego pobierania)
with uproot.open(data_urls[0]) as f:
    print("\nObiekty w pliku .root:", f.keys())
    
    # Główna tabela ze zdarzeniami (zwykle pierwszy klucz, np. 'analysis;1')
    tree_name = f.keys()[0]
    tree = f[tree_name]
    print(f"Otwieram drzewo '{tree_name}' | Liczba zdarzeń: {tree.num_entries}")
    print("Pierwsze 25 kolumn (gałęzi):", tree.keys()[:25])

    # Wczytaj próbnie 5 pierwszych zdarzeń dla podstawowych zmiennych leptonów
    branches = [b for b in ["lep_pt", "lep_eta", "lep_phi", "lep_e", "lep_charge", "lep_type"] if b in tree.keys()]
    events = tree.arrays(branches, entry_stop=5, library="ak")

print("\nPrzykładowe 1. zdarzenie:")
for b in branches:
    print(f"  {b}: {events[b][0]}")
