# coding=utf-8
import six, pandas as pd, io
src=io.open('dtale/column_builders.py',encoding='utf-8').read(); i=src.index('hidden_chars = six.u('); j=src.index('def get_cleaner_configs')
exec(compile((u'# coding=utf-8\n'+src[i:j]).encode('utf-8'),'x','exec'))
p="["+hidden_chars+"]+"; print(repr(hidden_chars), pd.__version__)
v=["€5 £3", "it’s 20°C", "café 東京", "a\tb\nc", "«؛،ـ» íà"]
print('bytes unchanged', list(pd.Series(v).str.replace(p,""))==v)
u=[six.u("caf\u00e9")+k+"\tb" for k in six.u("\x00 \x07 \x7f \u200b \ufeff").split(" ")]
print('unicode cleaned', list(pd.Series(u).str.replace(p,""))==[six.u("caf\u00e9\tb")]*5)
sc=dict(s=pd.Series(u)); exec("hidden_chars = {!r}\ns = s.str.replace('[' + hidden_chars + ']+', '')".format(hidden_chars), sc); print('exported', list(sc['s'])==[six.u("caf\u00e9\tb")]*5)
