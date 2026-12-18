import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import compute, grafico_svg
from .web import PAGINA_HTML

AGENTE="ara1686"; PORTA=16860; KIND="decay"; COR="#fbbf24"; NOME="Nuclear Physics Notebook"
PADRAO=[1000000,30,90]

def resultado(x,y,z):
    v,p=compute(KIND,x,y,z)
    return {"agente":AGENTE,"kind":KIND,"value":v,"parts":p,
            "inputs":{"x":x,"y":y,"z":z},"date":"2026-12-18"}

class Handler(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype):
        b=body.encode(); self.send_response(code)
        self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b)))
        self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGINA_HTML,"text/html; charset=utf-8")
        elif self.path=="/api/health":
            self._send(200,json.dumps({"ok":True,"agente":AGENTE,"porta":PORTA}),"application/json")
        elif self.path=="/api/demo":
            self._send(200,json.dumps(resultado(*PADRAO)),"application/json")
        else: self._send(404,"not found","text/plain")
    def do_POST(self):
        if self.path!="/api/calc": self._send(404,"not found","text/plain"); return
        try:
            d=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
            self._send(200,json.dumps(resultado(float(d["x"]),float(d["y"]),float(d["z"]))),"application/json")
        except Exception: self._send(400,"bad json","text/plain")
    def log_message(self,*a): pass

def main(argv=None):
    raw=list(sys.argv[1:] if argv is None else argv); args=[]; i=0
    while i<len(raw):
        if raw[i]=="--lang": i+=2
        else: args.append(raw[i]); i+=1
    if not args: print("usage: ara1686 demo|calc <file>|grafico [path]|serve|--version"); return 0
    cmd=args[0]
    if cmd in ("--version","version"): print("ara1686 1.0.0")
    elif cmd=="demo": print(json.dumps(resultado(*PADRAO),indent=2))
    elif cmd=="calc":
        d=json.load(open(args[1])); print(json.dumps(resultado(float(d["x"]),float(d["y"]),float(d["z"])),indent=2))
    elif cmd=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"
        open(out,"w").write(grafico_svg(NOME,COR,KIND,PADRAO)); print("wrote",out)
    elif cmd=="serve":
        print(f"ara1686 at http://127.0.0.1:{PORTA}"); HTTPServer(("127.0.0.1",PORTA),Handler).serve_forever()
    else: print("unknown command",file=sys.stderr); return 2
    return 0
