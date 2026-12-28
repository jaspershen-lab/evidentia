"""Make relative directory links explicit for a file:// copy of the site."""
import re,sys,zipfile
from pathlib import Path

root=Path(sys.argv[1])
dest=Path(sys.argv[2])
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for file in sorted(root.rglob('*')):
        if not file.is_file() or file==root/'en/index.html':
            continue
        data=file.read_bytes()
        if file.suffix=='.html':
            data=re.sub(rb'href="((?!https?:|mailto:)[^"#]+/)(?=["#])',rb'href="\1index.html',data)
        z.writestr('Evidentia/'+file.relative_to(root).as_posix(),data)
