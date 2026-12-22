import base64
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
r=lambda f:open(f).read()
open('index.html','w').write(f'''<!DOCTYPE html><meta charset=utf8><style>@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{b("anton.woff2")})}}@font-face{{font-family:Montserrat;font-weight:900;src:url(data:font/woff2;base64,{b("montserrat-latin-900-normal.woff2")})}}@font-face{{font-family:Montserrat;font-weight:800;src:url(data:font/woff2;base64,{b("montserrat-latin-800-normal.woff2")})}}body{{margin:0;background:#000}}</style><canvas id=c></canvas>
<script>{r("d3-array.min.js")}</script><script>{r("d3-geo.min.js")}</script><script>{r("topojson-client.min.js")}</script><script>{r("lib.js")}</script><script>{r("scenes.js")}</script><script>window.ready=init({r("timeline.json")},{r("land-110m.json")})</script>''')
