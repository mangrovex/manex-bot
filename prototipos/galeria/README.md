# MANEX-BOT · Figura fija de portada

La carpeta Portal contiene una figura fija en dos formatos de impresión equivalentes. Abrir MANEX-BOT-Fijo.3mf en el laminador para conservar las unidades o importar MANEX-BOT-Fijo.stl en milímetros al 100 %. Ambas opciones miden 95,38 × 61,39 × 158,40 mm. La figura es fija de una pieza. Los ejes y las placas son decorativos.

Usar Figura.png y Rostro.png como guía de pintura. El 3MF contiene una malla en milímetros sin colores, perfil de máquina ni instrucciones de extrusión.

## Primera prueba

Conservar las dos suelas sobre la cama y revisar capa por capa. Como punto de partida para PLA con boquilla de 0,4 mm, considerar 0,16 mm por capa y tres perímetros. Verificar soportes bajo manos, codos, mentón, auriculares, paneles y entrepierna. Comprobar el detalle de la sonrisa, los dedos, la antena y el emblema antes de lanzar la impresión.

## Evidencia digital · 25 de diciembre de 2026

Se consultaron las 12 rutas públicas de MANEX-BOT. Las seis imágenes y el ZIP V0.1 coincidieron byte por byte con el proyecto en BLACK. Se usaron robot.png y ficha.png para pose y proporciones, las láminas de ingeniería, arquitectura y plano para paneles y vistas secundarias, y logo.webp para el símbolo. El STL anterior de 250 mm y el objetivo conceptual de 400 mm corresponden a otras etapas. La pose y la profundidad de las vistas laterales se interpretaron donde las ilustraciones difieren.

Se midió la intersección dividida por la unión de las máscaras de opacidad de robot.png y Figura.png, ambas a 526 × 790 píxeles con umbral de alfa superior a 127. La coincidencia frontal es del 90,72 % para la figura fija. Esta cifra describe la superposición exterior desde una cámara y no mide la fidelidad del rostro, los colores o la geometría posterior.

Blender 5.3.1 verificó un volumen cerrado por figura sin advertencias. El 3MF se reabrió con lib3mf y se contrastaron unidades, vértices y triángulos contra el STL. Se comprobaron 990 secciones horizontales de área positiva por modelo a intervalos de 0,16 mm y dos apoyos en el primer corte. Con densidad uniforme, el centro de masa proyectado cae dentro del polígono de apoyo. Ver control.json y medidas.json por variante.

Pendientes de validación física quedan el laminado para una máquina concreta, la estabilidad con el relleno elegido, la resolución de los relieves y la retirada de soportes. La figura no incorpora electrónica.

## manex-bot 9369 · Revisión facial

Rostro.png conserva la pose de portada. Frente.png, Lateral.png (84°) y Perfil.png (90°) aíslan la cabeza y usan el casco como referencia. Se ajustaron la profundidad de las cuencas, los iris, la dirección de las pupilas, las cejas, la nariz y el contorno mandibular. La ficha conceptual tiene poca resolución y no determina por completo la curvatura de la cara. La iluminación y el color de los ojos solo aparecen en las vistas de presentación.

## Perfil y antena

La cabeza incorpora una nuca redondeada y una franja inferior de marfil que se prolonga bajo los auriculares. Se modificaron las órbitas, las pupilas, los párpados y las comisuras. La antena se inclina hacia atrás y hacia un lado. El difusor cian es decorativo. La ficha ampliada permite comparar la silueta, aunque su resolución no permite deducir la profundidad exacta de las órbitas ni la curvatura de la sonrisa. Comprobar la resistencia del cuello de la antena al retirar soportes en la primera prueba física.
