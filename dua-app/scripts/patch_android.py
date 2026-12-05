"""يضيف صلاحيات المايك والإشعارات إلى AndroidManifest.xml بعد cap add android"""
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
add = ''
for perm in ['android.permission.RECORD_AUDIO', 'android.permission.POST_NOTIFICATIONS']:
    if perm not in s:
        add += f'    <uses-permission android:name="{perm}" />\n'
if 'android.speech.RecognitionService' not in s:
    add += ('    <queries>\n        <intent>\n'
            '            <action android:name="android.speech.RecognitionService" />\n'
            '        </intent>\n    </queries>\n')
s = s.replace('</manifest>', add + '</manifest>', 1)
open(p, 'w', encoding='utf-8').write(s)
print('AndroidManifest patched')
