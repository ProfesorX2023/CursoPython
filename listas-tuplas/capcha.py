import random
import string
from captcha.image import ImageCaptcha

# 1. Configurar el generador de imágenes (puedes definir ancho y alto)
image_captcha = ImageCaptcha(width=280, height=90)

# 2. Generar un texto aleatorio (letras mayúsculas y números)
caracteres = string.ascii_uppercase + string.digits
texto_aleatorio = ''.join(random.choices(caracteres, k=5))

# 3. Crear la imagen y guardarla como archivo PNG
nombre_archivo = 'captcha.png'
image_captcha.write(texto_aleatorio, nombre_archivo)

print(f'CAPTCHA generado con éxito. El texto es: {texto_aleatorio}')
print(f'Guardado como {nombre_archivo}')