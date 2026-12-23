import pathlib, shutil
app = pathlib.Path('android/app')
java = app / 'src/main/java/uz/asosiy/tv'
shutil.copy('MainActivity.java', java / 'MainActivity.java')
shutil.copy('debug.keystore', app / 'debug.keystore')

g = app / 'build.gradle'
g.write_text(g.read_text()
             + '\nandroid { signingConfigs { debug { storeFile file("debug.keystore") } } }\n')

m = app / 'src/main/AndroidManifest.xml'
m.write_text(m.read_text()
             .replace('<application', '<application android:usesCleartextTraffic="true"', 1))
