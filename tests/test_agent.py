import json, re, threading, unittest, urllib.request
from http.server import HTTPServer
from pathlib import Path
from ara1686_pkg.core import compute, grafico_svg
from ara1686_pkg.cli import Handler, KIND, PADRAO, NOME, COR, resultado
from ara1686_pkg.web import PAGINA_HTML

class TestAgent(unittest.TestCase):
    def test_demo_value(self):
        v,p=compute(KIND,*PADRAO)
        self.assertAlmostEqual(v,125000.0,delta=abs(125000.0)*1e-9+1e-9)
        self.assertEqual(len(p),3)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(NOME,COR,KIND,PADRAO),grafico_svg(NOME,COR,KIND,PADRAO))
    def test_trilingual_keys(self):
        m=re.search(r"const I18N=(\{.*?\});let lang",PAGINA_HTML,re.S)
        d=json.loads(m.group(1))
        self.assertEqual(sorted(d["en"]),sorted(d["pt"]))
        self.assertEqual(sorted(d["en"]),sorted(d["es"]))
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage"):
            self.assertIn(s,PAGINA_HTML)
    def test_readmes(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            t=Path(f).read_text()
            self.assertIn("README.pt-BR.md",t); self.assertIn("README.es.md",t)
    def test_server(self):
        srv=HTTPServer(("127.0.0.1",0),Handler); port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara1686","porta":16860})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertIsInstance(d["value"],(int,float))
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/calc",
                data=b'{"x":1,"y":2,"z":3}',headers={"Content-Type":"application/json"})
            c=json.load(urllib.request.urlopen(req)); self.assertEqual(len(c["parts"]),3)
            idx=urllib.request.urlopen(f"http://127.0.0.1:{port}/").read().decode()
            self.assertIn("ARA 1686",idx)
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
