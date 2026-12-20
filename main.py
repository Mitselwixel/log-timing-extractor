import re,os
g=os.getenv
i,o=g('MAKEFUN_INPUT_DIR','/input'),g('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i)
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(i+'/'+f).read())))))