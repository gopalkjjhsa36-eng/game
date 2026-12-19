[app]
title = Tic Tac Toe
package.name = tictactoe
package.domain = org.game
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

# Sirf zaroori requirements taaki build fail na ho
requirements = python3,kivy==2.3.0

orientation = portrait
fullscreen = 0

# Android SDK/NDK stable settings
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
android.api = 35
android.skip_update = True
android.accept_sdk_license = True
