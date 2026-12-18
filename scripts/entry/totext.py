import sys,re,html,pathlib
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
for f in sorted(src.glob('*.htm')):
    t=f.read_text(errors='replace')
    t=re.sub(r'(?is)<(script|style).*?</\1>','',t)
    t=re.sub(r'(?i)<br\s*/?>|</p>|</div>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>','',t)).replace('\xa0',' ')
    t='\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in t.splitlines())
    t=re.sub(r'\n{2,}','\n',t)
    (out/(f.stem+'.txt')).write_text(t)
