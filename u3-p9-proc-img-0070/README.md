# UIII Act 9: Procesamiento de Imágenes con OpenCV y Python
- **Alumno:** Axel Guzman
- **Número de Control:** 0070
- **Número de Lista:** 26 (Artista asignado: **David Bowie**)
- **Asignatura:** Soluciona problemas de Visión Artificial

---

## 1. Estructura de Carpetas y Archivos
![alt text](image-1.png)
```text
u3-p9-proc-img-0070/
├── imagenes-originales/
│   ├── imagen-original-0070.jpg
│   └── imagen-secundaria-0070.jpg
├── resultados-img-0070/
│   ├── 00-imagen-original.jpg
│   ├── 01-traslacion.jpg
│   ├── 02-rotacion-30-grados.jpg
│   ├── 02-rotacion-45-grados.jpg
│   ├── 02-rotacion-75-grados.jpg
│   ├── 03-volteo-horizontal.jpg
│   ├── 04-volteo-vertical.jpg
│   ├── 05-cizallamiento-horizontal.jpg
│   ├── 06-cizallamiento-vertical.jpg
│   ├── 07-escalado-acercar.jpg
│   ├── 08-escalado-alejar.jpg
│   ├── 09-suma.jpg
│   ├── 10-resta.jpg
│   ├── 11-multiplicacion.jpg
│   ├── 12-division.jpg
│   ├── 13-enmascaramiento.jpg
│   ├── 13b-enmascaramiento-rectangular.jpg
│   ├── 13c-enmascaramiento-triangular.jpg
│   └── 14-fusion.jpg
├── codigo-proc-img-0070.py
├── requirements.txt
└── README.md
```

---

## 2. Imágenes de Entrada (David Bowie)
| Imagen Principal (`imagen-original-0070.jpg`) | Imagen Secundaria (`imagen-secundaria-0070.jpg`) |
| :---: | :---: |
| ![Principal](./imagenes-originales/imagen-original-0070.jpg) | ![Secundaria](./imagenes-originales/imagen-secundaria-0070.jpg) |

---

## 3. Resultados Paso a Paso (Original vs. Procesada)

### 01. Traslación (`warpAffine`)
Desplaza la imagen 100 píxeles a la derecha y 50 hacia abajo manteniendo sus dimensiones originales.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`01-traslacion.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/01-traslacion.jpg) |

### 02a. Rotación 30° (`getRotationMatrix2D`)
Gira la fotografía 30 grados en sentido antihorario tomando como eje el centro de la imagen.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`02-rotacion-30-grados.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/02-rotacion-30-grados.jpg) |

### 02b. Rotación 45° (`getRotationMatrix2D`)
Gira la fotografía 45 grados alrededor del centro.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`02-rotacion-45-grados.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/02-rotacion-45-grados.jpg) |

### 02c. Rotación 75° (`getRotationMatrix2D`)
Gira la fotografía 75 grados alrededor del centro.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`02-rotacion-75-grados.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/02-rotacion-75-grados.jpg) |

### 03. Volteo Horizontal (`cv2.flip(img, 1)`)
Refleja la imagen en espejo de izquierda a derecha.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`03-volteo-horizontal.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/03-volteo-horizontal.jpg) |

### 04. Volteo Vertical (`cv2.flip(img, 0)`)
Invierte la imagen de arriba hacia abajo.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`04-volteo-vertical.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/04-volteo-vertical.jpg) |

### 05. Cizallamiento Horizontal
Inclina la imagen horizontalmente aplicando un factor de `0.3` proporcional a la coordenada vertical.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`05-cizallamiento-horizontal.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/05-cizallamiento-horizontal.jpg) |

### 06. Cizallamiento Vertical
Inclina la imagen verticalmente aplicando un factor de `0.3` proporcional a la coordenada horizontal.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`06-cizallamiento-vertical.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/06-cizallamiento-vertical.jpg) |

### 07. Escalado Acercar (`fx=1.5, fy=1.5`)
Amplía las dimensiones al 150% usando interpolación `cv2.INTER_LINEAR`.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`07-escalado-acercar.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/07-escalado-acercar.jpg) |

### 08. Escalado Alejar (`fx=0.5, fy=0.5`)
Reduce las dimensiones al 50% usando interpolación `cv2.INTER_AREA`.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`08-escalado-alejar.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/08-escalado-alejar.jpg) |

### 09. Suma de Imágenes (`cv2.add`)
Suma píxel a píxel la imagen principal y la imagen secundaria de David Bowie saturando valores en 255.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`09-suma.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/09-suma.jpg) |

### 10. Resta de Imágenes (`cv2.subtract`)
Calcula la diferencia píxel a píxel entre ambas imágenes limitando los valores negativos a 0.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`10-resta.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/10-resta.jpg) |

### 11. Multiplicación (`cv2.multiply`)
Multiplica los valores de intensidad de ambas imágenes aplicando escala `1.0 / 255.0`.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`11-multiplicacion.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/11-multiplicacion.jpg) |

### 12. División (`cv2.divide`)
Divide los píxeles de la primera imagen entre la segunda evitando la división entre cero.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`12-division.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/12-division.jpg) |

### 13. Enmascaramiento Circular (`bitwise_and`)
Conserva únicamente la región circular central de la imagen original.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`13-enmascaramiento.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/13-enmascaramiento.jpg) |

### 13b. Reto: Enmascaramiento Rectangular
Conserva únicamente un recuadro central mediante `cv2.rectangle`.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`13b-enmascaramiento-rectangular.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/13b-enmascaramiento-rectangular.jpg) |

### 13c. Reto: Enmascaramiento Triangular
Conserva una región triangular sobre el rostro mediante `cv2.fillPoly`.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`13c-enmascaramiento-triangular.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/13c-enmascaramiento-triangular.jpg) |

### 14. Fusión de Imágenes (`cv2.addWeighted`)
Combina la imagen principal (60%) y la secundaria (40%) mediante transparencia ponderada.

| Imagen Original (`imagen-original-0070.jpg`) | Resultado Procesado (`14-fusion.jpg`) |
| :---: | :---: |
| ![Original](./imagenes-originales/imagen-original-0070.jpg) | ![Resultado](./resultados-img-0070/14-fusion.jpg) |

---

## 4. Cuestionario de Evaluación Contestado

1. **¿Qué función de OpenCV permite trasladar una imagen?**
   La función `cv2.warpAffine()`, aplicando una matriz de transformación afín de `2x3` con los desplazamientos horizontales ($t_x$) y verticales ($t_y$).
2. **¿Qué diferencia existe entre rotación y volteo?**
   La rotación gira la imagen cualquier ángulo alrededor de un punto central, mientras que el volteo (`cv2.flip`) refleja la imagen como un espejo sobre el eje horizontal o vertical.
3. **¿Qué sucede cuando se modifica el ángulo de rotación?**
   Cambia la inclinación de la imagen; ángulos positivos giran en sentido antihorario y negativos en sentido horario, pudiendo recortar las esquinas si no se ajusta el lienzo.
4. **¿Para qué se utiliza `cv2.warpAffine()`?**
   Para aplicar transformaciones geométricas lineales (traslación, rotación y cizallamiento) mediante una matriz de transformación `2x3`.
5. **¿Qué diferencia existe entre cizallamiento horizontal y vertical?**
   El cizallamiento horizontal desplaza las filas de píxeles en función de su coordenada vertical ($y$), mientras que el vertical desplaza las columnas en función de su coordenada horizontal ($x$).
6. **¿Qué significa `fx=1.5` en `cv2.resize()`?**
   Significa que el ancho de la imagen se escalará al `150%` (1.5 veces su tamaño horizontal original).
7. **¿Por qué las imágenes deben tener las mismas dimensiones para las operaciones aritméticas de esta práctica?**
   Porque las operaciones se realizan elemento por elemento (píxel a píxel) entre ambas matrices y deben tener exactamente la misma forma `(alto, ancho, canales)`.
8. **¿Qué sucede cuando se suman dos imágenes?**
   Se suman los valores BGR de los píxeles correspondientes aumentando el brillo general; con `cv2.add()`, cualquier suma mayor a `255` se satura en `255` (blanco).
9. **¿Para qué sirve una máscara?**
   Para aislar o conservar únicamente una región de interés (ROI) de la imagen (donde la máscara vale `255`) y ocultar el resto en negro (`0`).
10. **¿Qué función permite fusionar dos imágenes mediante porcentajes?**
    La función `cv2.addWeighted()`, mediante los pesos `alpha` y `beta` cuya suma equivale al `100%` (`1.0`).

---

## 5. Salida de Ejecución en Consola
![alt text](image.png)
```text
Imagen principal leida correctamente (David Bowie - Lista 26).

Ancho: 640 pixeles

Alto: 480 pixeles

Imagen guardada: 00-imagen-original.jpg

Imagen guardada: 01-traslacion.jpg

Imagen guardada: 02-rotacion-30-grados.jpg

Imagen guardada: 02-rotacion-45-grados.jpg

Imagen guardada: 02-rotacion-75-grados.jpg

Imagen guardada: 03-volteo-horizontal.jpg

Imagen guardada: 04-volteo-vertical.jpg

Imagen guardada: 05-cizallamiento-horizontal.jpg

Imagen guardada: 06-cizallamiento-vertical.jpg

Imagen guardada: 07-escalado-acercar.jpg

Imagen guardada: 08-escalado-alejar.jpg

Imagen guardada: 09-suma.jpg

Imagen guardada: 10-resta.jpg

Imagen guardada: 11-multiplicacion.jpg

Imagen guardada: 12-division.jpg

Imagen guardada: 13-enmascaramiento.jpg

Imagen guardada: 13b-enmascaramiento-rectangular.jpg

Imagen guardada: 13c-enmascaramiento-triangular.jpg

Imagen guardada: 14-fusion.jpg



Practica terminada! Todos los resultados estan en: C:\IA_Gpo3H\VA-0070\unidad III\u3-p9-proc-img-0070\u3-p9-proc-img-0070\resultados-img-0070
```