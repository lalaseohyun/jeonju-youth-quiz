# 수정 후 실행: python bump.py  → 모든 js/css 주소에 새 버전 번호를 붙여 브라우저 캐시를 무시하게 한다
import io, re, glob, time
v = time.strftime('%m%d%H%M')
pat = re.compile(r"""(?<=['"])((?:\./|js/|css/|\./js/)[\w./-]+\.(?:js|css))(?:\?v=\w+)?(['"])""")
for f in glob.glob('*.html') + glob.glob('js/*.js'):
    s = io.open(f, encoding='utf-8').read()
    n = pat.sub(lambda m: f"{m.group(1)}?v={v}{m.group(2)}", s)
    if n != s: io.open(f, 'w', encoding='utf-8', newline='\n').write(n); print(f)
print('version', v)
