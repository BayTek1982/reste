import re
src=open('/home/user/reste/app.html',encoding='utf-8').read()
src=src.replace('const SITE=false;','const SITE=true;',1)
head_end=src.index('<style>')
head=src[:head_end]; rest=src[head_end:]
head=head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
extra='''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Lebensmittel-Retter: Vorrat mit Haltbarkeit eintragen, rechtzeitig gewarnt werden, Reste-Rezepte finden. Daten bleiben auf dem Gerät.">
<meta name="theme-color" content="#0a0e13">
<link rel="manifest" href="manifest.json">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Reste-Retter">
'''
sw='''<script>if('serviceWorker' in navigator){addEventListener('load',()=>{navigator.serviceWorker.register('sw.js').catch(()=>{})})}</script>
'''
out='<!doctype html>\n<html lang="de">\n<head>\n'+extra+head+'</head>\n<body>\n'+rest.replace('<div class="wrap">','</head-sentinel>',0)
# move style into head: split at end of </style>
i=out.index('</style>')+len('</style>')
out=out[:i]+'\n'+out[i:]
out=out.replace('</head>\n<body>\n<style>','<style>',1)
j=out.index('</style>')+len('</style>')
out=out[:j]+'\n</head>\n<body>'+out[j:]
out=out.rstrip()+'\n'+sw+'</body>\n</html>\n'
open('/home/user/reste/index.html','w',encoding='utf-8').write(out)
