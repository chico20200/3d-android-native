# Plan: Taller 01

`[x]` = hecho y verificado. Capturas: `evidencias/capturas.md`.

## Fase 1 · Entorno (25 puntos)
- [x] 1.1 Revisar herramientas (Android Studio 2026.2.3, SDK 34 a 37, Build Tools 34 a 36, ADB 37.0.1, JDK 25)
- [x] 1.2 Conectar el teléfono con depuración USB (HONOR X5d, Android 15, API 35)
- [x] 1.3 Comprobar compatibilidad de ARCore: el teléfono NO figura como compatible (`evidencias/diagnostico_arcore.txt`)
- [x] 1.4 Capturas del entorno

## Fase 2 · Primera app nativa (25 puntos)
- [x] 2.1 Crear el proyecto (Empty Activity, Kotlin, Compose): AGP 9.5.3, Gradle 9.6.0, Kotlin 2.2.10
- [x] 2.2 Nombre ("Sebastian Chico") e imagen
- [x] 2.3 Campo de texto, botón y saludo
- [x] 2.4 Segunda pantalla con navegación: Navigation Compose 2.10.2
- [x] 2.5 Ejecutar en el teléfono y generar el APK de depuración: `apk/PrimeraApp-debug.apk`

## Fase 3 · Realidad aumentada (25 + 15 puntos)
- [x] 3.1 Clonar el repositorio oficial y copiar `samples/hello_ar_kotlin` a `HelloAR` (ARCore SDK 1.58.0, commit a56a896)
- [x] 3.2 Sincronizar Gradle y compilar sin modificaciones: Gradle 9.5.1, AGP 9.3.0
- [x] 3.3 Permiso de cámara, plano detectado, objeto colocado y anclaje observado, en `Taller_AR_API_30` con el emulador 36.4.10 (`evidencias/diagnostico_emulador.txt`)
- [x] 3.4 Cambiar el modelo 3D y demostrar el cambio: robot con birrete (`HelloAR/herramientas/crear_robot.py`), captura 14
- [x] 3.5 Generar el APK: `apk/HelloAR-debug.apk`

## Fase 4 · Documentación y entrega (10 puntos)
- [x] 4.1 README: ejecución, dependencias, versiones, dificultades y 5 preguntas de reflexión
- [x] 4.2 Reunir los dos APK (`apk/`) y las capturas (`evidencias/`)
- [x] 4.3 Video de 1:58: https://youtube.com/shorts/Eu1VO6DNLqg
- [x] 4.4 Repositorio público con las apps en carpetas independientes: https://github.com/chico20200/3d-android-native
