# Build studio.html and pipeline.html from src/*_template.html by embedding src/ref/*.jpg as base64.
import base64, glob, os
here = os.path.dirname(os.path.abspath(__file__))
for page in ('studio', 'pipeline'):
    s = open(os.path.join(here, page + '_template.html'), encoding='utf-8').read()
    for f in glob.glob(os.path.join(here, 'ref', '*.jpg')):
        s = s.replace(f'__{os.path.basename(f)[:-4]}__', base64.b64encode(open(f, 'rb').read()).decode())
    open(os.path.join(here, '..', page + '.html'), 'w', encoding='utf-8').write(s)
