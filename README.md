# Taller 01: Android nativo y ARCore

**Estudiante:** Sebastian Chico · Escuela Politécnica Nacional

Este repositorio contiene dos aplicaciones Android nativas, hechas en Kotlin:

| Carpeta | Aplicación | APK |
| --- | --- | --- |
| [`PrimeraApp/`](PrimeraApp) | Saludo personalizado y segunda pantalla, con Jetpack Compose | [`PrimeraApp-debug.apk`](apk/PrimeraApp-debug.apk) |
| [`HelloAR/`](HelloAR) | Realidad aumentada con ARCore: coloca un robot con birrete sobre el piso | [`HelloAR-debug.apk`](apk/HelloAR-debug.apk) |

**Video de demostración:** [ver en YouTube](https://youtube.com/shorts/Eu1VO6DNLqg)

## Versiones

| Herramienta | PrimeraApp | HelloAR |
| --- | --- | --- |
| Gradle | 9.6.0 | 9.5.1 |
| Android Gradle Plugin | 9.5.3 | 9.3.0 |
| Android mínimo | 7.0 (API 24) | 7.0 (API 24) |
| SDK de compilación y objetivo | API 37 | API 37 |

Entorno: Ubuntu, Android Studio 2026.2.3, JDK 25 (incluido en Android Studio) y ADB 37.0.1.

## Dependencias principales

**PrimeraApp**
- Kotlin 2.2.10
- Jetpack Compose (BOM 2026.02.01) y Material 3: la interfaz.
- Navigation Compose 2.10.2: el paso entre pantallas.

**HelloAR**
- ARCore SDK 1.58.0: seguimiento, detección de planos y anclas.
- `de.javagl:obj` 0.4.0: lectura del modelo 3D en formato `.obj`.

## Cómo ejecutar

### PrimeraApp
1. Abrir la carpeta `PrimeraApp` en Android Studio y esperar a que Gradle sincronice.
2. Conectar un teléfono con la depuración USB activada, o iniciar un emulador.
3. Pulsar **Run**.

También se puede instalar el APK directamente:

```bash
adb install apk/PrimeraApp-debug.apk
```

### HelloAR
Necesita un [dispositivo compatible con ARCore](https://developers.google.com/ar/devices) que tenga instalados los Servicios de Google Play para RA.

1. Abrir la carpeta `HelloAR` en Android Studio y pulsar **Run**, o instalar el APK:
   ```bash
   adb install apk/HelloAR-debug.apk
   ```
2. Aceptar el permiso de cámara.
3. Apuntar al piso y moverse despacio hasta que aparezca la malla.
4. Tocar la malla para colocar el robot.

**En emulador** se usó un Pixel 5 virtual con Android 11 (API 30, x86_64), la cámara trasera en `VirtualScene` y el emulador 36.4.10. Hay que instalar en él los Servicios de Google Play para RA en su versión para emulador, que se publica en el [repositorio de ARCore](https://github.com/google-ar/arcore-android-sdk/releases). El emulador se inicia así:

```bash
emulator -avd Taller_AR_API_30 -no-snapshot -gpu host -feature -Vulkan
```

Con el emulador abierto, este script repite la demostración. Mueve la cámara virtual y toca la malla de forma automática; ARCore detecta el piso y crea el ancla en vivo.

```bash
python3 HelloAR/herramientas/demo_emulador.py 15
```

## Personalización de Hello AR

HelloAR parte del ejemplo oficial [`hello_ar_kotlin`](https://github.com/google-ar/arcore-android-sdk/tree/main/samples/hello_ar_kotlin) de Google (licencia Apache 2.0). El peón original se reemplazó por un robot con birrete:

1. El script [`crear_robot.py`](HelloAR/herramientas/crear_robot.py) arma el robot con cajas, cilindros y esferas. Genera la forma (`robot.obj`) y las texturas de color, brillo y metal (`.png`).
2. Los archivos se guardan en `HelloAR/app/src/main/assets/models/`.
3. En [`HelloArRenderer.kt`](HelloAR/app/src/main/java/com/google/ar/core/examples/kotlin/helloar/HelloArRenderer.kt) se cambiaron los nombres de los archivos `pawn` por los de `robot`.

| Modelo original | Modelo personalizado |
| --- | --- |
| <img src="evidencias/13b_ar_objeto_angulo_inicial.png" width="240" alt="Peón original de ARCore sobre la malla"> | <img src="evidencias/14_ar_modelo_nuevo.png" width="240" alt="Robot con birrete sobre la malla"> |

## Capturas

**PrimeraApp**

| Pantalla principal | Saludo | Segunda pantalla |
| --- | --- | --- |
| <img src="evidencias/06_app_principal.png" width="200" alt="Pantalla principal"> | <img src="evidencias/07_app_saludo.png" width="200" alt="Saludo personalizado"> | <img src="evidencias/08_app_segunda_pantalla.png" width="200" alt="Segunda pantalla"> |

**HelloAR**

| Plano detectado | Objeto colocado | El mismo objeto desde otro ángulo |
| --- | --- | --- |
| <img src="evidencias/11_ar_plano_detectado.png" width="200" alt="Malla sobre el piso"> | <img src="evidencias/12_ar_objeto_original.png" width="200" alt="Objeto colocado"> | <img src="evidencias/13_ar_objeto_otro_angulo.png" width="200" alt="Objeto desde otro ángulo"> |

La lista completa, con el entorno y la compilación, está en [`evidencias/capturas.md`](evidencias/capturas.md).

## Dificultades encontradas

| Problema | Causa | Solución |
| --- | --- | --- |
| El teléfono (HONOR X5d) no ejecuta ARCore | No está en la lista oficial y no declara giroscopio ([diagnóstico](evidencias/diagnostico_arcore.txt)) | Usar un emulador |
| ADB no reconocía el teléfono | La conexión fallaba a través de un hub USB | Conectarlo directo al computador |
| Hello AR se cerraba en el emulador con Android 17 | Los gráficos se procesaban por software y no soportaban el sombreador del ejemplo | Usar la tarjeta gráfica con `-gpu host` |
| "Failed to create AR session" en Android 17 y 14 | ARCore busca la cámara `0`, y en esas imágenes del emulador la trasera se llama `10` | Usar Android 11 |
| Fallos reportados de ARCore con emuladores recientes | Esas versiones no entregan bien las imágenes a ARCore | Usar el emulador 36.4.10 |
| El objeto se movía o desaparecía | Al mover rápido la cámara virtual, la imagen y los sensores simulados se desfasan y ARCore pierde el seguimiento | Mover la cámara despacio |

El detalle está en [`diagnostico_emulador.txt`](evidencias/diagnostico_emulador.txt).

## Preguntas de reflexión

**1. ¿Qué diferencias hay entre el desarrollo nativo y Flutter o Ionic?**
Una app nativa se escribe para un solo sistema, en este caso Android con Kotlin, y usa directamente sus herramientas y sensores. Flutter e Ionic permiten usar un mismo código en Android y iOS: Flutter dibuja su propia interfaz e Ionic usa tecnologías web. Ahorran trabajo, pero para funciones como ARCore suelen necesitar complementos que conecten con la parte nativa.

**2. ¿Qué función cumplen Gradle y el Android SDK?**
El Android SDK contiene las bibliotecas y herramientas para crear apps Android, como las API de cada versión y ADB. Gradle automatiza la construcción: descarga las dependencias, compila el código y genera el APK.

**3. ¿Qué sensores utiliza una aplicación de realidad aumentada?**
Principalmente la cámara, el acelerómetro y el giroscopio. La cámara reconoce puntos del entorno, y los otros dos miden el movimiento y la rotación del teléfono. Algunos dispositivos también tienen un sensor de profundidad. En este taller, el teléfono no declaraba giroscopio y no era compatible.

**4. ¿Qué función cumple ARCore?**
Permite que el teléfono entienda el espacio. Sigue la posición de la cámara, detecta superficies y estima la luz. Con esa información, un ancla mantiene el objeto virtual en un punto fijo del mundo real. ARCore no dibuja el objeto: en Hello AR, de eso se encarga OpenGL.

**5. ¿Qué aplicación empresarial podría desarrollar con realidad aumentada?**
Una aplicación para diseñar muebles a la medida de un espacio real. El usuario escanearía el lugar con el teléfono para obtener sus dimensiones, y la app propondría muebles que encajen o generaría uno nuevo en 3D, visible a escala real en ese sitio. Al aprobarlo, entregaría la lista de cortes con medidas para enviarla a una carpintería y solo armar el mueble en casa. El principal reto es la precisión: como las medidas de RA son aproximadas, habría que confirmar las importantes con una cinta métrica antes de cortar.
