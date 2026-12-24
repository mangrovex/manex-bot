## ADDED Requirements

### Requirement: Portal en español
El portal SHALL presentar navegación en español, identidad oficial, documentación de arquitectura, mecánica, electrónica, IA, Odoo y seguridad.

#### Scenario: Consulta técnica
- **WHEN** un lector abre cualquier página del portal
- **THEN** puede navegar hacia las demás áreas y reconocer el estado del componente.

### Requirement: Evidencia del avance
El portal SHALL etiquetar los conceptos y las pruebas pendientes.

#### Scenario: Descarga de la geometría V0.1
- **WHEN** el lector descarga el ZIP
- **THEN** ve que la malla no constituye una carcasa funcional ni un componente validado físicamente.

### Requirement: Publicación reproducible
El proyecto SHALL compilar y probar el contenido antes de desplegar en GitHub Pages.

#### Scenario: Cambio aprobado en main
- **WHEN** la rama principal recibe un cambio
- **THEN** el workflow compila, prueba y despliega si las comprobaciones son satisfactorias.
