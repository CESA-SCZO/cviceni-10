# Cvičení 10

**Klonování repozitáře:**
- Klávesa Windows + R -> cmd -> Enter
```
mkdir c:\SCZO_2026
cd C:\SCZO_2026
git clone https://cesta.ke.forked.git.repozitari
uv sync
```

**Úkol 1:**
- Vytvořte obraz s jedním bílým bodem a zobrazte jeho Houghův prostor (sinusovka).
- Přidejte druhý bod a pozorujte průsečík sinusovek (= přímka spojující body).
- Přidejte třetí bod na stejnou přímku a pozorujte Houghův prostor.
- Přidejte čtvrtý bod mimo přímku a pozorujte Houghův prostor.
- Najděte maxima v Houghově prostoru a vykreslete přímky podle rovnice ρ = x·cos θ + y·sin θ.


**Úkol 2:**
- Načtěte soubor Binar_circle.mat, zobrazte a vytvořte hrubou hranovou reprezentaci.
- Vypočtěte Houghův prostor pro kružnice pomocí funkce hough_circle a zobrazte jeho řez pro vybraný poloměr.
- Detekujte kružnice pomocí funkce hough_circle_peaks a vykreslete je.

**Úkol 3:**
- Načtěte obrázek hokejove_hriste.png, převeďte na šedotónový. 
- Vytvořte jeho finální hranovou reprezentaci (canny) a zobrazte. 
- Určete vhodné poloměry pro detekci kružnic a dané kružnice detekujte a zobrazte.
- Detekujte linie v obraze a zobrazte.

**Závěr cvičení:**
```
git add .
git commit –m „message“
git push origin main
```