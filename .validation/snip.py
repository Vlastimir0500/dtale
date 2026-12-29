import pandas as pd
print('pandas',pd.__version__)
data=['\u20ac5 \u00a33','it\u2019s 20\u00b0C','caf\u00e9 \u6771\u4eac','a\tb\nc','  ','a b','x\u200by\ufeff\x00\xad\x9fz']
for d in (None,object):
    for c in ('hidden_chars','space_vals_to_empty'):
        sc=dict(df=pd.DataFrame(dict(foo=pd.Series(data,dtype=d)))); exec(open('/tmp/%s.py'%c).read(),sc); g=list(sc['s'])
        want=data[:6]+['xyz'] if c=='hidden_chars' else data[:4]+['']+data[5:]
        print(sc['df'].foo.dtype,c,g==want)
import sys,re,importlib.util
src=open('dtale/column_builders.py',encoding='utf-8').read(); i=src.index('hidden_chars = six.u('); j=src.index('def get_cleaner_configs')
import subprocess; subprocess.run([sys.executable,'-m','pip','install','-q','six']); import six; a=dict(six=six); exec(src[i:j],a)
b={}; exec(open('/tmp/hidden_chars.py').read().split('\n',1)[1].rsplit('\n',1)[0],b)
S=lambda p:{x for x in range(0x110000) if re.match('['+p+']',chr(x))}
A=S(a['hidden_chars']); print('same characters in Python and TypeScript:',A==S(b['hidden_chars']),len(A))
import unicodedata; print({unicodedata.category(chr(x)) for x in A})
