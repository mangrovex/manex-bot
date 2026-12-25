# MANEX-BOT Mini · ensayo mecánico 01

Altura de 158,4 mm con antena y ancho de 89,2 mm en reposo. Figura de perfil delgado para probar proporciones y mover a mano nueve ejes en el plano frontal. La cabeza se inclina y las extremidades se abren lateralmente. Los codos y las rodillas no flexionan hacia delante. Los pies están integrados. Para ensayar poses, apoyar la figura sobre una mesa o sostenerla.

![Dos vistas del modelo sin tornillos](vista.png)

Los colores de la imagen sugieren un acabado pintado. El GLB muestra el montaje sin herrajes en metros. Usar únicamente los STL para laminar en milímetros.

## Primero, el cupón

1. Imprimir dos copias de `STL/00_cupon.stl`. Como punto de partida para FDM con PLA, usar boquilla de 0,4 mm, capa de 0,2 mm, cuatro perímetros, cinco capas de fondo y techo y 20 % de relleno. Mantener la escala al 100 %. Revisar los voladizos en el laminador, especialmente los relieves de la cara.
2. Con la muesca a la izquierda, los taladros miden 3,2 / 3,4 / 3,6 mm. Superponer ambos cupones con una arandela intermedia y ensayar el tornillo en el centro. Debe girar sin forzar el plástico ni presentar juego lateral excesivo.
3. Si funciona mejor otro diámetro, cambiar D en generar.py y regenerar antes de imprimir. También se puede ajustar la compensación de agujeros del laminador y repetir el cupón. Evitar escalar el robot porque cambiaría el ajuste de todos los ejes.

## Piezas y herrajes de prueba

Imprimir una vez `bandeja.stl` (159,8 × 165,6 mm más margen de cama) **o** una vez cada STL del 01 al 08, incluidas ambas variantes I y D. Las caras planas ya están en la base. Las cubetas se imprimen abiertas hacia arriba. Revisar la primera capa. Usar archivos individuales si se necesitan colores distintos o una cama menor.

- 9 tornillos M3 × 20 mm de cabeza baja, 9 tuercas autoblocantes M3 y 27 arandelas planas de 3,2 × 7 × 0,5 mm. Comprobar las dimensiones reales y que la rosca alcance el inserto de retención. Usar cabezas de hasta 7 mm de diámetro.
- Cinta removible para presentar las tapas. Para fijarlas después de probar el conjunto, usar adhesivo compatible con el filamento solo sobre el borde de las cubetas.
- Llave y destornillador adecuados a los herrajes. Mantener las piezas pequeñas fuera del alcance de niños.

## Montaje de prueba

I y D corresponden a la izquierda y derecha de quien mira al robot de frente. Todos los relieves miran al observador. El orden de cada eje desde el frente es tornillo, arandela, pieza delantera, arandela, pieza trasera, arandela y tuerca. Las dos pestañas tienen 6 mm de espesor cada una. La separación entre ellas es de 0,5 mm.

| Eje | Delante | Detrás |
|---|---|---|
| Cuello | Pestaña superior de 03 | Pestaña de 01, antena arriba |
| Hombros | Laterales altos de 03 | 05, extremo más cercano al centro del robot |
| Caderas | Laterales bajos de 03 | 06 |
| Codos | 07 con mano integrada | Extremo libre de 05 |
| Rodillas | 08 con bota integrada | Extremo libre de 06 |

1. Presentar las piezas según la imagen. Colocar primero cuello, hombros y caderas. Añadir codos y rodillas.
2. Ajustar poco a poco hasta que cada articulación se mueva a mano. Detenerse si roza, se agrieta o se deforma. Revisar el espacio para las tuercas y el saliente de los tornillos.
3. Alinear las orejas de 02 sobre 01 y el extremo estrecho de 04 sobre la zona inferior de 03. Presentar en seco y sujetar las tapas por el perímetro. Comprobar el recorrido antes de fijarlas.
4. Registrar diámetro elegido, material, juego, roces y pérdida de fricción tras varios ciclos. Las tapas carecen de encaje a presión.

## Bitácora digital · 25 de diciembre de 2026

Se generaron 12 piezas y un cupón. Cada STL individual se reabrió como un volumen cerrado conexo, con orientación coherente y sin triángulos de área cero. Ver dimensiones y recuentos en control.csv. Se comprobó el montaje neutro sin solapes de volumen y con espacio para ejes de 3 mm y arandelas de 7,2 mm de diámetro exterior como gálibo. Se ensayó por separado una pose de 5° de cuello y una de 10° hacia fuera en cada eje restante, solo entre piezas impresas. Son muestras discretas, sin barrido continuo ni simulación de fuerzas.

Pendientes de prueba física quedan impresión, tolerancias, recorrido útil con herrajes, cierre, desgaste y estabilidad. Las cubetas de cabeza y tronco tienen paredes nominales de 2 mm. Este ensayo excluye electrónica, motores y fabricación definitiva. La figura estática V0.1 se conserva aparte.

## Regeneración opcional

En esta carpeta con Python 3.10 y un entorno virtual activo, ejecutar `python -m pip install -r requirements.txt` y después `python generar.py`. El programa vuelve a escribir los STL, la vista, el GLB y el CSV. Mantener las aserciones de Python activadas.
