# === 1) Install dependencies ===
!pip -q install qrcode[pil] pillow

# === 2) Imports ===
import qrcode
from qrcode.constants import ERROR_CORRECT_Q
from IPython.display import display, Image, HTML
from pathlib import Path

# === 3) Konfigurasi ===
DATA_URL = "https://tech.msync.my.id/"     # ganti kalau perlu
PNG_PATH = Path("qr_tech_msync.png")
TXT_PATH = Path("qr_tech_msync_ascii.txt")

# === 4) Generate QR standar (PNG, paling mudah discan) ===
qr = qrcode.QRCode(
    version=None,                 # otomatis pilih ukuran optimal
    error_correction=ERROR_CORRECT_Q,  # toleransi error tinggi
    box_size=10,                  # ukuran kotak untuk PNG
    border=4,                     # quiet zone
)
qr.add_data(DATA_URL)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save(PNG_PATH)

# === 5) Generate QR versi ASCII monospaced (untuk terminal/teks) ===
matrix = qr.get_matrix()  # grid True/False
ascii_qr = "\n".join("".join("██" if c else "  " for c in row) for row in matrix)
TXT_PATH.write_text(ascii_qr, encoding="utf-8")

# === 6) Tampilkan hasil + link download ===
print("== QR ASCII (gunakan font monospaced) ==")
display(HTML(f"<pre style='font:14px/14px monospace'>{ascii_qr}</pre>"))

print("\n== QR PNG ==")
display(Image(filename=str(PNG_PATH)))

print("\nFile tersimpan:")
print(f"- PNG : {PNG_PATH.resolve()}")
print(f"- ASCII: {TXT_PATH.resolve()}")

# Link download (klik di output)
display(HTML(f"""
<p>
  <a href="{PNG_PATH}" download>⬇️ Download QR PNG</a><br>
  <a href="{TXT_PATH}" download>⬇️ Download QR ASCII (.txt)</a>
</p>
"""))
