python3 -c '
from PIL import Image, ImageDraw, ImageFont

# Création du fond blanc (380x96 px)
banner = Image.new("RGB", (380, 96), "white")

# Chargement et redimensionnement de la photo (80x80 px)
photo = Image.open("/home/nicolas/nicolasduminil.github.io/assets/images/me.jpeg").resize((80, 80))
banner.paste(photo, (4, 8))

draw = ImageDraw.Draw(banner)
# Cadre bleu autour de la photo et barre verticale de séparation
draw.rectangle([2, 6, 85, 89], outline="#0056b3", width=2)
draw.line([(98, 8), (98, 88)], fill="#0056b3", width=3)

# Chargement des polices Ubuntu
try:
    f_name = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
    f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
    f_comp = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
except:
    f_name = f_title = f_comp = ImageFont.load_default()

# Écriture du texte à droite de la photo
draw.text((112, 12), "Nicolas DUMINIL", fill="#111111", font=f_name)
draw.text((112, 38), "Senior Software Architect", fill="#0056b3", font=f_title)
draw.text((112, 60), "Simplex Software EURL", fill="#555555", font=f_comp)

banner.save("/home/nicolas/banniere-signature.png")
print("Bannière créée : /home/nicolas/banniere-signature.png")
'
