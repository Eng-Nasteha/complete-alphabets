from PIL import Image
import pytesseract
from google.cloud import translate_v2 as translate

# OCR: soo saar qoraal Carabi ah
img = Image.open("arabi.png")
arabic_text = pytesseract.image_to_string(img, lang="ara")

print("Qoraal Carabi laga helay:")
print(arabic_text)

# Translation: Carabi -> Soomaali
client = translate.Client()
result = client.translate(arabic_text, source_language="ar", target_language="so")

print("\nTarjumaad Soomaali:")
print(result["translatedText"])
