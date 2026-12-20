# Calculadora Kivy para Android

Aplicación de calculadora desarrollada con Python, Kivy y KivyMD. Incluye operaciones básicas, porcentaje, decimales, cambio de signo e historial local.

## Archivos principales

- `main.py`: código de la aplicación.
- `requirements.txt`: dependencias de Python.
- `buildozer.spec`: configuración para compilar el APK Android.
- `.github/workflows/build-apk.yml`: compilación automática mediante GitHub Actions.

## Generar el APK desde GitHub

1. Crea un repositorio en GitHub, por ejemplo `calculadora-kivy`.
2. Sube todos los archivos y carpetas de este proyecto a la raíz del repositorio. Debes incluir la carpeta `.github/workflows`.
3. En GitHub abre la pestaña **Actions** y habilita los workflows si GitHub lo solicita.
4. Entra en **Construir APK Android**, pulsa **Run workflow** y confirma con el botón verde.
5. Espera a que termine el trabajo. Abre la ejecución completada y descarga el artefacto **calculadora-apk** en la sección **Artifacts**.

## Publicar el APK en Releases

Cuando quieras crear una versión descargable desde la sección Releases:

```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions compilará el APK y lo adjuntará a la publicación de esa etiqueta. El repositorio debe permitir que el `GITHUB_TOKEN` escriba en Releases (permisos configurados en el workflow).

## Ejecutar en PC

Se recomienda Python 3.10 u 3.11 para ejecutar localmente:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Nota

El APK se compila en GitHub Actions; no se genera al subir únicamente los archivos del proyecto. La primera compilación puede tardar varios minutos porque Buildozer descarga Android SDK/NDK y otras dependencias.
