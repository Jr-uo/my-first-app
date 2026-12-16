
[app]

title = My First App

package.name = myfirstapp
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 0.1

requirements = python3,kivy
p4a.branch = develop
orientation = portrait

fullscreen = 0

android.api = 35
android.minapi = 24
android.ndk = 27c
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
