[app]
# Nombre que aparecerá debajo del icono en Android
title = Calculadora

# Identificador único de la aplicación (puedes personalizarlo)
package.name = calculadora
package.domain = com.leonidas

# Carpeta donde está main.py
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json

version = 1.0.0

# Dependencias de Python y de la aplicación
requirements = python3,kivy==2.3.1,kivymd==1.2.0

orientation = portrait
fullscreen = 0

# Android
android.api = 35
android.minapi = 23
android.ndk = 27c
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.release_artifact = apk
android.debug_artifact = apk

# Evita incluir archivos innecesarios
source.exclude_dirs = .git,.github,.venv,venv,bin,.buildozer

[buildozer]
log_level = 2
warn_on_root = 1
