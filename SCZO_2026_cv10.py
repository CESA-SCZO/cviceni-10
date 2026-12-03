# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread
from skimage.color import rgb2gray
from skimage.transform import hough_line, hough_line_peaks, hough_circle, hough_circle_peaks
from scipy.io import loadmat
from scipy.signal import convolve2d
from skimage.feature import canny

plt.close('all')
plt.rcParams['image.cmap'] = 'gray'

# %% Ukol 1
# =============================================================================
# 1. Vytvořte obraz s jedním bílým bodem a zobrazte jeho Houghův prostor (sinusovka).
# 2. Přidejte druhý bod a pozorujte průsečík sinusovek (= přímka spojující body).
# 3. Přidejte třetí bod na stejnou přímku a pozorujte Houghův prostor.
# 4. Přidejte čtvrtý bod mimo přímku a pozorujte Houghův prostor.
# 5. Najděte maxima v Houghově prostoru a vykreslete přímky podle rovnice
#    rho = x*cos(theta) + y*sin(theta).
# =============================================================================

# Pozor: obraz se indexuje matrix[radek, sloupec], tedy matrix[y, x]


def show_hough(matrix, title):
    """Spočítá Houghovu transformaci pro přímky a zobrazí obraz vedle Houghova prostoru."""
    h, theta, d = hough_line(matrix)
    # h ... akumulátor (počet hlasů), theta ... úhly [rad], d ... vzdálenosti rho [px]
    bounds = (np.rad2deg(theta[0]), np.rad2deg(theta[-1]), d[-1], d[0])

    plt.figure()
    plt.subplot(1, 2, 1)
    plt.imshow(matrix)
    plt.title(title)

    plt.subplot(1, 2, 2)
    plt.imshow(h, extent=bounds, aspect='auto')
    plt.title(f'Houghův prostor (max = {h.max():.0f})')
    plt.xlabel('Úhel theta [°]')
    plt.ylabel('Vzdálenost rho [px]')
    plt.show()

    return h, theta, d


# 1. Jeden bod -> jedna sinusovka
matrix = np.zeros([200, 200])
matrix[50, 50] = 1
show_hough(matrix, '1 bod')

# 2. Přidejte druhý bod
point_2 = ...  # (radek, sloupec)
matrix[point_2] = 1
show_hough(matrix, '2 body')

# 3. Přidejte třetí bod na přímku spojující první dva body
point_3 = ...  # (radek, sloupec)
matrix[point_3] = 1
show_hough(matrix, '3 body na přímce')

# 4. Přidejte čtvrtý bod mimo přímku
point_4 = ...  # (radek, sloupec)
matrix[point_4] = 1
h, theta, d = show_hough(matrix, '4. bod mimo přímku')

# 5. Najděte maxima v Houghově prostoru a vykreslete přímky
accums, angles, dists = ...  # Aplikujte fci hough_line_peaks

x = np.arange(0, 200)
plt.figure()
plt.imshow(matrix)
for accum, angle, dist in zip(accums, angles, dists):
    y = ...  # z rovnice rho = x*cos(theta) + y*sin(theta) vyjádřete y
    plt.plot(x, y, label=f'theta = {np.rad2deg(angle):.0f}°, rho = {dist:.0f}, hlasy = {accum}')
plt.xlim(0, 199)
plt.ylim(199, 0)
plt.legend(fontsize=8)
plt.title('Nalezené přímky')
plt.show()


# %% Ukol 2
# =============================================================================
# Načtěte soubor Binar_circle.mat, zobrazte a vytvořte hrubou hranovou reprezentaci.
# Vypočtěte Houghův prostor pro kružnice pomocí fce hough_circle a zobrazte jeho řez pro vybraný poloměr.
# Detekujte kružnice pomocí fce hough_circle_peaks a vykreslete je.
# =============================================================================

image_object = loadmat('data/Binar_circle.mat')
image = image_object.get('bw')

# Hrubá hranová reprezentace - velikost gradientu ze Sobelova filtru
sobel_mask = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])

Idx = ...  # Konvoluce obrazu se Sobelovou maskou
Idy = ...  # Konvoluce obrazu s transponovanou Sobelovou maskou
gradient_img = ...  # Velikost gradientu
RER = ...  # Prahováním velikosti gradientu získejte RER

plt.figure()
plt.subplot(1, 2, 1)
plt.imshow(image)
plt.title('Obraz')
plt.subplot(1, 2, 2)
plt.imshow(RER)
plt.title('Hrubá hranová reprezentace')
plt.show()

# Houghův prostor pro kružnice
hough_radius = ...  # definujte vhodné velikosti poloměru pro prohledávání
hough_res = ...  # Aplikujte fci hough_circle na RER našeho obrazu
# hough_res má tvar (počet poloměrů, řádky, sloupce) - pro každý poloměr jeden 2D obraz hlasů

# Zobrazení řezu Houghovým prostorem pro vybraný poloměr
r_show = ...  # vyberte jeden z prohledávaných poloměrů
plt.figure()
plt.imshow(hough_res[hough_radius == r_show][0])
plt.title(f'Houghův prostor pro r = {r_show}')
plt.show()

accums, cx, cy, radii = ...  # Aplikujte fci hough_circle_peaks pro získání středu a poloměru kružnic
# cx = sloupec, cy = řádek

# Vizualizace
figure, axes = plt.subplots()
plt.imshow(image)
draw_circle = plt.Circle((cx[0], cy[0]), radii[0], fill=False, color='blue', linewidth=3)
axes.add_artist(draw_circle)
draw_circle = plt.Circle((cx[1], cy[1]), radii[1], fill=False, color='red', linewidth=3)
axes.add_artist(draw_circle)
plt.title('Nalezené kružnice')
plt.show()

# %% Ukol 3
# =============================================================================
# Načtěte obrázek hokejove_hriste.png, převeďte na šedotónový.
# Vytvořte jeho finální hranovou reprezentaci (canny) a zobrazte.
# Určete vhodné poloměry pro detekci kružnic a dané kružnice detekujte a zobrazte.
# Detekujte linie v obraze a zobrazte.
# =============================================================================
img = ...  # Načtěte obraz hokejove_hriste.png a převeďte na šedotónový (pozor, PNG má 4 kanály)
plt.figure()
plt.imshow(img)
plt.show()

FER = ...  # Získejte FER pomocí Cannyho detektoru
plt.figure()
plt.imshow(FER)
plt.show()

# Detekce kružnic
hough_radii = ...  # zvolte vhodné rozmezí poloměrů pro detekci kružnic
hough_res = ...  # Aplikujte fci hough_circle na FER našeho obrazu
accums, cx, cy, radii = ...  # Aplikujte fci hough_circle_peaks, zadejte vhodný počet kružnic

# Vykreslení
figure, axes = plt.subplots()
plt.imshow(FER)
for center_x, center_y, radius in zip(cx, cy, radii):
    draw_circle = plt.Circle((center_x, center_y), radius, fill=False, color='red', linewidth=2)
    axes.add_artist(draw_circle)
plt.show()

# Detekce linií
tested_angles = ...  # zvolte prohledávané úhly (v radiánech)
h, theta, d = ...  # Aplikujte fci hough_line na FER našeho obrazu s prohledáváním daných úhlů
hspace, angles, dists = ...  # Aplikujte fci hough_line_peaks pro získání parametrů přímek

figure, axes = plt.subplots()
plt.imshow(FER)
for _, angle, dist in zip(hspace, angles, dists):
    (x0, y0) = dist * np.array([np.cos(angle), np.sin(angle)])
    axes.axline((x0, y0), slope=np.tan(angle + np.pi / 2))
plt.tight_layout()
plt.show()
