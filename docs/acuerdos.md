# Acuerdos: Taller 01

Mandan sobre todo lo demás. Enunciado: `Taller_01_Android_Nativo_ARCore.pdf`.

| Decisión | Acuerdo |
| --- | --- |
| Objetivo | Configurar Android nativo, crear una primera app en Kotlin y ejecutar una experiencia básica de RA con ARCore |
| Dónde se ejecuta | Fase 2: teléfono HONOR X5d por USB. Fase 3: emulador x86_64, porque el teléfono no es compatible con ARCore |
| Reparto del trabajo | Claude escribe el código en pasos pequeños y lo explica; el estudiante ejecuta, valida, toma capturas y hace los commits |
| App de la Fase 2 | Plantilla Empty Activity, Kotlin y Jetpack Compose. Se escribe un nombre, se pulsa el botón y aparece un saludo |
| Personalización de la Fase 3 | Reemplazar el modelo 3D de Hello AR por otro (.obj con su textura) |
| Nivel de seguridad | Laboratorio |
| Reflexión | Va en el README, como pide el taller |

## Lo que no incluimos
| Qué | Por qué |
| --- | --- |
| Ionic, Flutter y Unity | El enunciado los prohíbe |
| Motor 3D propio | El enunciado pide partir de Hello AR |
| Guardar datos, usar internet o iniciar sesión en la primera app | El taller no lo pide |

## Riesgos
| Riesgo | Plan B |
| --- | --- |
| **Ocurrió:** el teléfono no admite ARCore | Emulador x86_64 o un teléfono compatible prestado; si tampoco funciona, documentar diagnóstico, compilación y análisis (el enunciado lo permite) |
| Hello AR usa un Gradle incompatible con el JDK 25 de Android Studio | Ajustar la versión de Gradle o usar otro JDK |
| El modelo 3D nuevo no se ve bien | Ajustar escala y textura, o usar un modelo más simple |

## Pendiente de confirmar
- Fecha límite de entrega.
