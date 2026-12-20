
[app]
title = Calculadora

package.name = calculadora
package.domain = com.leonidas

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json

version = 1.0.0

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

# Evitar actualizaciones automaticas del SDK
android.skip_update = True

# Excluir archivos innecesarios
source.exclude_dirs = .git,.github,.venv,venv,bin,.buildozer

[buildozer]
log_level = 2
warn_on_root = 1
