"""Génère le QR code pointant vers la page GitHub Pages.

Usage : python generer_qr.py
Sortie : qrcode.png et qrcode.svg dans ce dossier.
"""

import qrcode
import qrcode.image.svg

URL = "https://youpmat.github.io/qr-page/"


def main():
    # Version PNG (haute correction d'erreur : résiste mieux à l'impression)
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(URL)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save("qrcode.png")

    # Version SVG (vectorielle : reste nette à n'importe quelle taille)
    qr_svg = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
        image_factory=qrcode.image.svg.SvgPathImage,
    )
    qr_svg.add_data(URL)
    qr_svg.make(fit=True)
    qr_svg.make_image().save("qrcode.svg")

    print(f"QR généré pour : {URL}")


if __name__ == "__main__":
    main()
