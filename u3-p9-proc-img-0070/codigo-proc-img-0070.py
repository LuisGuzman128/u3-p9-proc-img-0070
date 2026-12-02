# ===========================================================================
# UIII Act 9: Procesamiento de Imagenes con OpenCV y Python
# Alumno: Axel Guzman | NC: 0070 | Lista: 26 (David Bowie)
# ===========================================================================
import os
import cv2
import numpy as np
from pathlib import Path

# --------------------------------------------------
# 1. RUTAS DEL PROYECTO
# --------------------------------------------------
CARPETA_PROYECTO = Path(__file__).resolve().parent
CARPETA_IMAGENES = CARPETA_PROYECTO / 'imagenes-originales'
CARPETA_RESULTADOS = CARPETA_PROYECTO / 'resultados-img-0070'
RUTA_ORIGINAL = CARPETA_IMAGENES / 'imagen-original-0070.jpg'
RUTA_SECUNDARIA = CARPETA_IMAGENES / 'imagen-secundaria-0070.jpg'

CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

# Control de ventanas emergentes (desactivar automaticamente solo en ejecucion batch)
MOSTRAR_VENTANAS = os.environ.get('MODO_BATCH') != '1'

# --------------------------------------------------
# 2. LEER LAS IMAGENES ORIGINALES
# --------------------------------------------------
imagen = cv2.imread(str(RUTA_ORIGINAL))
imagen_b = cv2.imread(str(RUTA_SECUNDARIA))

if imagen is None:
    raise FileNotFoundError(f'No se pudo leer la imagen principal: {RUTA_ORIGINAL}')
if imagen_b is None:
    raise FileNotFoundError(f'No se pudo leer la imagen secundaria: {RUTA_SECUNDARIA}')

alto, ancho = imagen.shape[:2]

if imagen.shape != imagen_b.shape:
    imagen_b = cv2.resize(imagen_b, (ancho, alto), interpolation=cv2.INTER_AREA)

print('Imagen principal leida correctamente (David Bowie - Lista 26).')
print('Ancho:', ancho, 'pixeles')
print('Alto:', alto, 'pixeles')

# --------------------------------------------------
# 3. FUNCION PARA GUARDAR Y MOSTRAR RESULTADOS
# --------------------------------------------------
def guardar_mostrar(nombre, resultado):
    ruta = CARPETA_RESULTADOS / nombre
    guardado = cv2.imwrite(str(ruta), resultado)
    if not guardado:
        raise OSError(f'No se pudo guardar el archivo: {ruta}')
    print('Imagen guardada:', ruta.name)
    if MOSTRAR_VENTANAS:
        cv2.imshow(nombre, resultado)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

guardar_mostrar('00-imagen-original.jpg', imagen)

# --------------------------------------------------
# 4. TRASLACION
# --------------------------------------------------
matriz_traslacion = np.float32([
    [1, 0, 100],
    [0, 1, 50]
])
imagen_trasladada = cv2.warpAffine(imagen, matriz_traslacion, (ancho, alto))
guardar_mostrar('01-traslacion.jpg', imagen_trasladada)

# --------------------------------------------------
# 5. ROTACION: 30, 45 Y 75 GRADOS
# --------------------------------------------------
centro = (ancho // 2, alto // 2)
for angulo in [30, 45, 75]:
    matriz_rotacion = cv2.getRotationMatrix2D(centro, angulo, 1.0)
    imagen_rotada = cv2.warpAffine(imagen, matriz_rotacion, (ancho, alto))
    guardar_mostrar(f'02-rotacion-{angulo}-grados.jpg', imagen_rotada)

# --------------------------------------------------
# 6. VOLTEAR: HORIZONTAL Y VERTICAL
# --------------------------------------------------
imagen_horizontal = cv2.flip(imagen, 1)
guardar_mostrar('03-volteo-horizontal.jpg', imagen_horizontal)

imagen_vertical = cv2.flip(imagen, 0)
guardar_mostrar('04-volteo-vertical.jpg', imagen_vertical)

# --------------------------------------------------
# 7. CIZALLAMIENTO: HORIZONTAL Y VERTICAL
# --------------------------------------------------
factor_horizontal = 0.3
matriz_cizallamiento_h = np.float32([
    [1, factor_horizontal, 0],
    [0, 1, 0]
])
imagen_cizallada_h = cv2.warpAffine(imagen, matriz_cizallamiento_h, (ancho, alto))
guardar_mostrar('05-cizallamiento-horizontal.jpg', imagen_cizallada_h)

factor_vertical = 0.3
matriz_cizallamiento_v = np.float32([
    [1, 0, 0],
    [factor_vertical, 1, 0]
])
imagen_cizallada_v = cv2.warpAffine(imagen, matriz_cizallamiento_v, (ancho, alto))
guardar_mostrar('06-cizallamiento-vertical.jpg', imagen_cizallada_v)

# --------------------------------------------------
# 8. ESCALADO: ACERCAR Y ALEJAR
# --------------------------------------------------
imagen_acercada = cv2.resize(imagen, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_LINEAR)
guardar_mostrar('07-escalado-acercar.jpg', imagen_acercada)

imagen_alejada = cv2.resize(imagen, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
guardar_mostrar('08-escalado-alejar.jpg', imagen_alejada)

# --------------------------------------------------
# 9. ARITMETICA DE IMAGENES: PIXEL A PIXEL
# --------------------------------------------------
suma = cv2.add(imagen, imagen_b)
guardar_mostrar('09-suma.jpg', suma)

resta = cv2.subtract(imagen, imagen_b)
guardar_mostrar('10-resta.jpg', resta)

multiplicacion = cv2.multiply(imagen, imagen_b, scale=1.0 / 255.0)
guardar_mostrar('11-multiplicacion.jpg', multiplicacion)

divisor = np.where(imagen_b == 0, 1, imagen_b).astype(np.uint8)
division = cv2.divide(imagen, divisor, scale=255.0)
guardar_mostrar('12-division.jpg', division)

# --------------------------------------------------
# 10. ENMASCARAMIENTO (CIRCULAR + RETO RECTANGULAR Y TRIANGULAR)
# --------------------------------------------------
# 10.1 Mascara circular oficial
mascara = np.zeros((alto, ancho), dtype=np.uint8)
centro_mascara = (ancho // 2, alto // 2)
radio = min(ancho, alto) // 4
cv2.circle(mascara, centro_mascara, radio, 255, -1)
imagen_enmascarada = cv2.bitwise_and(imagen, imagen, mask=mascara)
guardar_mostrar('13-enmascaramiento.jpg', imagen_enmascarada)

# 10.2 Reto adicional: Mascara rectangular
mascara_rect = np.zeros((alto, ancho), dtype=np.uint8)
cv2.rectangle(mascara_rect, (ancho // 4, alto // 6), (3 * ancho // 4, 5 * alto // 6), 255, -1)
imagen_mask_rect = cv2.bitwise_and(imagen, imagen, mask=mascara_rect)
guardar_mostrar('13b-enmascaramiento-rectangular.jpg', imagen_mask_rect)

# 10.3 Reto adicional: Mascara triangular
mascara_tri = np.zeros((alto, ancho), dtype=np.uint8)
puntos_tri = np.array([
    [ancho // 2, alto // 8],
    [ancho // 5, 7 * alto // 8],
    [4 * ancho // 5, 7 * alto // 8]
], np.int32)
cv2.fillPoly(mascara_tri, [puntos_tri], 255)
imagen_mask_tri = cv2.bitwise_and(imagen, imagen, mask=mascara_tri)
guardar_mostrar('13c-enmascaramiento-triangular.jpg', imagen_mask_tri)

# --------------------------------------------------
# 11. FUSION DE IMAGENES
# --------------------------------------------------
imagen_fusionada = cv2.addWeighted(imagen, 0.6, imagen_b, 0.4, 0)
guardar_mostrar('14-fusion.jpg', imagen_fusionada)

print('\nPractica terminada! Todos los resultados estan en:', CARPETA_RESULTADOS)
print("Axel Guzman | NC: 0070 | Lista: 26 (David Bowie)")