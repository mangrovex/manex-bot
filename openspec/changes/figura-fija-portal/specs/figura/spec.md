## ADDED Requirements
### Requirement: Figura fija
La entrega SHALL conservar la pose de portada y los dos apoyos.
#### Scenario: Preparar la impresión
- **WHEN** se importa el modelo en milímetros
- **THEN** forma un volumen cerrado de 158,4 mm de altura.

### Requirement: Comprobación facial
La figura SHALL disponer de vistas del rostro independientes de la pose del cuerpo.
#### Scenario: Revisar la profundidad ocular
- **WHEN** se consulta la figura de portada
- **THEN** se incluyen renders frontal, lateral a 84° y de perfil a 90° respecto del casco.

#### Scenario: Revisar la silueta lateral
- **WHEN** se observa el casco desde el lateral derecho a 90°
- **THEN** se distinguen la curvatura posterior de la antena, el auricular, el ojo y el contorno de la sonrisa y del mentón.
