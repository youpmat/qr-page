"""Supprime le fond d'un portrait et le place sur un fond doré.

Usage : python remove_bg.py [chemin_de_l_image]
Sorties :
  assets/portrait.png      -> personnage avec fond transparent
  assets/portrait-gold.png -> personnage sur fond doré
"""

import sys

import cv2
import numpy as np

SRC = sys.argv[1] if len(sys.argv) > 1 else "assets/portrait-original.jpg"
OUT_ALPHA = "assets/portrait.png"
OUT_GOLD = "assets/portrait-gold.png"


def main():
    img = cv2.imread(SRC)
    if img is None:
        raise SystemExit(f"Image introuvable : {SRC}")

    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]

    # Couleur du fond (bande du haut, sans le visage)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    band = lab[: int(h * 0.14)].reshape(-1, 3)
    bg_color = np.median(band, axis=0)
    dist_bg = np.linalg.norm(lab - bg_color, axis=2)

    # --- Masque initial ---
    # 0 = fond sûr, 2 = premier plan probable, 1 = premier plan sûr
    mask = np.zeros((h, w), np.uint8)

    # Silhouette globale : tête + épaules jusqu'aux bords
    polygon = np.array([
        [0.31, 0.17], [0.69, 0.17], [0.72, 0.45], [0.85, 0.62],
        [1.00, 0.86], [1.00, 1.00], [0.00, 1.00], [0.00, 0.86],
        [0.15, 0.62], [0.28, 0.45],
    ])
    pts = (polygon * np.array([w, h])).astype(np.int32)
    zone = np.zeros((h, w), np.uint8)
    cv2.fillPoly(zone, [pts], cv2.GC_PR_FGD)
    mask[zone == cv2.GC_PR_FGD] = cv2.GC_PR_FGD

    # Premier plan sûr : intérieur du visage, torse, bas de l'image
    sure_fg = np.zeros((h, w), np.uint8)
    cv2.ellipse(sure_fg, (int(w * 0.49), int(h * 0.40)),
                (int(w * 0.145), int(h * 0.185)), 0, 0, 360, 1, -1)
    cv2.ellipse(sure_fg, (int(w * 0.50), int(h * 0.83)),
                (int(w * 0.26), int(h * 0.20)), 0, 0, 360, 1, -1)
    sure_fg[yy > h * 0.90] = 1
    mask[sure_fg == 1] = cv2.GC_FGD

    # Fond sûr détecté par couleur, sauf la chemise et le visage
    protect_shirt = (yy > h * 0.60) & (xx > w * 0.28) & (xx < w * 0.72)
    color_bg = (dist_bg < 20) & ~protect_shirt & (sure_fg == 0)
    mask[color_bg] = cv2.GC_BGD

    bg_model = np.zeros((1, 65), np.float64)
    fg_model = np.zeros((1, 65), np.float64)
    cv2.grabCut(img, mask, None, bg_model, fg_model, 10, cv2.GC_INIT_WITH_MASK)

    fg = np.where(
        (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0
    ).astype(np.uint8)

    # Un seul composé, léger rétrécissement pour supprimer le liseré clair
    count, labels, stats, _ = cv2.connectedComponentsWithStats((fg > 0).astype(np.uint8), 8)
    if count > 1:
        biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        fg = np.where(labels == biggest, 255, 0).astype(np.uint8)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    fg = cv2.erode(fg, kernel, iterations=1)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, kernel)
    alpha = cv2.GaussianBlur(fg, (3, 3), 0)

    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    bgra[:, :, 3] = alpha
    cv2.imwrite(OUT_ALPHA, bgra)

    # --- Fond doré ---
    t = yy / max(h - 1, 1)
    base = np.zeros((h, w, 3), np.float32)
    base[:, :, 0] = 12 + t * 10
    base[:, :, 1] = 19 + t * 20
    base[:, :, 2] = 28 + t * 32

    cx, cy = w * 0.5, h * 0.42
    d = np.sqrt(((xx - cx) / w) ** 2 + ((yy - cy) / h) ** 2)
    glow = np.clip(1 - d * 2.2, 0, 1)[..., None]
    gold = np.array([70, 175, 235], np.float32)
    base = base * (1 - glow * 0.75) + gold * glow * 0.75

    a = (alpha.astype(np.float32) / 255)[..., None]
    comp = np.clip(
        bgra[:, :, :3].astype(np.float32) * a
        + np.clip(base, 0, 255) * (1 - a), 0, 255
    ).astype(np.uint8)

    cv2.imwrite(OUT_GOLD, comp)
    print(f"OK -> {OUT_ALPHA} et {OUT_GOLD} ({w}x{h})")


if __name__ == "__main__":
    main()
