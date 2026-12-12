[app]
title = AI Auto Tool Pro
package.name = aiautotool
package.domain = org.termuxai
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,txt
version = 1.0
requirements = python3,kivy,requests,urllib3,chardet,idna,certifi
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,SYSTEM_ALERT_WINDOW
android.api = 35
android.minapi = 23
android.ndk = 28c
android.ndk_api = 23
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True
android.debug_artifact = apk

[buildozer]
log_level = 2
warn_on_root = 0
