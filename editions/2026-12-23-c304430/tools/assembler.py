"""Assemble le livre complet stacks_fr_116.tex à partir des 116 chapitres (Python 3, sans autre dépendance).

    python tools/assembler.py            vérifie les empreintes des sources et écrit stacks_fr_116.tex
    python tools/assembler.py --verifier compare avec le fichier présent, sans rien écrire

Les transformations (titres de chapitres, préfixes des étiquettes, navigation, index, notice de licence) sont celles de
tools/pinned_assembler.py, repris de l'édition du 30 septembre 2026 ; seule la révision suivie a changé. S'y ajoute la
page « Historique » (front/historique.tex), que la licence demande, et les deux annexes (annexes/glossaire.tex et
annexes/notations.tex), placées après l'index et la licence, avant la bibliographie.
"""
import ast,hashlib,json,sys,types
from pathlib import Path
R=Path(__file__).resolve().parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest().upper()
def load():
    tree=ast.parse((R/'tools/pinned_assembler.py').read_text(encoding='utf-8')); N=[]
    for n in tree.body:
        if isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef)): N.append(n)
        elif isinstance(n,ast.Assign) and all(isinstance(x,ast.Name) and x.id in('EXPECTED_COMMIT','EXPECTED_CHAPTERS','STANDARD_LABELS') for x in n.targets): N.append(n)
    m=types.ModuleType('fr_assembler'); sys.modules[m.__name__]=m; exec(compile(ast.Module(body=N,type_ignores=[]),'pinned_assembler.py','exec'),m.__dict__); return m
def main():
    m=load(); S=[]
    for it in json.loads((R/'manifests/SOURCES.json').read_text(encoding='utf-8'))['chapters']:
        p=R/'chapters'/it['file']; raw=p.read_bytes()
        if sha(raw)!=it['sha256']: raise SystemExit('empreinte différente : '+it['file'])
        text=p.read_text(encoding='utf-8'); title,iss=m.standalone_text_issues(text,it['stem'])
        if iss: raise SystemExit(f"{it['file']} : {iss}")
        S.append(m.SelectedSource(part=0,chapter=it['chapter'],stem=it['stem'],path=p,recorded_path='chapters/'+it['file'],byte_count=len(raw),sha256=it['sha256'],title=title,manifest_role='edition',text=text))
    nav=(R/'chapters.tex').read_text(encoding='utf-8'); en,st=m.parse_navigation(nav); at,note=m.attribution_blocks(m.contributors_text(R/'CONTRIBUTORS'))
    D=dict(preamble=m.transformed_preamble(R/'preamble.tex'),gfdl=m.extract_gfdl(R/'chapters/001_introduction.fr.tex'),attribution=at,non_endorsement=note,navigation=nav,navigation_entries=en,navigation_captions=dict(en),part_starts=st)
    ix,_=m.generate_corpus_index(S,'Index généré automatiquement'); data,_,ck=m.assemble_once(S,ix,D)
    k=b'\\end{verbatim}\n\n\\tableofcontents'; assert data.count(k)==1
    data=data.replace(k,b'\\end{verbatim}\n\n'+(R/'front/historique.tex').read_bytes().replace(b'\r\n',b'\n')+b'\\tableofcontents'); b=b'\\bibliography{my}'; j=data.rindex(b)
    data=data[:j]+b''.join((R/'annexes'/x).read_bytes().replace(b'\r\n',b'\n')+b'\n' for x in ('glossaire.tex','notations.tex'))+data[j:]; f=R/'stacks_fr_116.tex'
    if '--verifier' in sys.argv: ok=f.exists() and f.read_bytes()==data
    else: f.write_bytes(data); ok=True
    print('identique' if ok and '--verifier' in sys.argv else 'écrit' if ok else 'DIFFÉRENT',f.name,len(data),'octets',sha(data),'étiquettes',ck['labels_total'],'renvois',ck['refs_total']); return 0 if ok else 1
if __name__=='__main__': sys.stdout.reconfigure(encoding='utf-8'); sys.exit(main())
