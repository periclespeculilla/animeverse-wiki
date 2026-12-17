"""Servidor local JSON/XML y SQLite para Animeverse. Ejecutar: python backend/server.py"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import sqlite3, json
ROOT=Path(__file__).resolve().parents[1]; DB=ROOT/'database.sqlite'
def connect():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with connect() as c:
    c.executescript('''CREATE TABLE IF NOT EXISTS series(id INTEGER PRIMARY KEY,title TEXT,year INTEGER,category TEXT,studio TEXT,score REAL,symbol TEXT,synopsis TEXT);CREATE TABLE IF NOT EXISTS comments(id INTEGER PRIMARY KEY,alias TEXT,message TEXT);CREATE TABLE IF NOT EXISTS app_meta(key TEXT PRIMARY KEY,value TEXT);''')
    if c.execute('select count(*) from series').fetchone()[0]==0:
        import xml.etree.ElementTree as ET
        root=ET.parse(ROOT/'data/catalogo.xml').getroot()
        c.executemany('INSERT INTO series VALUES(?,?,?,?,?,?,?,?)',[(int(n.get('id')),n.findtext('titulo'),int(n.findtext('anio')),n.findtext('categoria'),n.findtext('estudio'),float(n.findtext('nota')),n.findtext('simbolo'),n.findtext('sinopsis')) for n in root])
        c.execute("INSERT OR REPLACE INTO app_meta(key,value) VALUES('catalog_synopsis','v2')")
    elif c.execute("SELECT value FROM app_meta WHERE key='catalog_synopsis'").fetchone() is None:
        # Migración única para la BD creada por la versión anterior del proyecto.
        import xml.etree.ElementTree as ET
        root=ET.parse(ROOT/'data/catalogo.xml').getroot()
        c.executemany('UPDATE series SET synopsis=? WHERE id=?',[(n.findtext('sinopsis'),int(n.get('id'))) for n in root])
        c.execute("INSERT INTO app_meta(key,value) VALUES('catalog_synopsis','v2')")
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT),**kw)
    def send_json(self,obj,status=200):
        data=json.dumps(obj,ensure_ascii=False).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    def do_GET(self):
        if self.path=='/api/series':
            with connect() as c:self.send_json([dict(r) for r in c.execute('select * from series order by title')])
        elif self.path=='/api/catalogo.xml':
            with connect() as c: rows=c.execute('select * from series').fetchall()
            xml='<?xml version="1.0" encoding="UTF-8"?><catalogo>'+''.join(f'<serie id="{r["id"]}"><titulo>{r["title"]}</titulo><anio>{r["year"]}</anio><categoria>{r["category"]}</categoria><estudio>{r["studio"]}</estudio><nota>{r["score"]}</nota><simbolo>{r["symbol"]}</simbolo><sinopsis>{r["synopsis"]}</sinopsis></serie>' for r in rows)+'</catalogo>';b=xml.encode();self.send_response(200);self.send_header('Content-Type','application/xml; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
        elif self.path=='/api/comments':
            with connect() as c:self.send_json([dict(r) for r in c.execute('select alias,message from comments order by id desc')])
        else: super().do_GET()
    def do_POST(self):
        data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))) or b'{}')
        with connect() as c:
            if self.path=='/api/series':
                c.execute('insert into series(title,year,category,studio,score,symbol,synopsis) values(?,?,?,?,?,?,?)',(data['title'],data['year'],data['category'],data.get('studio',''),data.get('score',0),data.get('symbol','アニメ'),data['synopsis']));data['id']=c.execute('select last_insert_rowid()').fetchone()[0]
            elif self.path=='/api/comments': c.execute('insert into comments(alias,message) values(?,?)',(data['alias'][:30],data['message'][:300]))
        self.send_json(data,201)
    def do_PUT(self):
        data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))));i=int(self.path.rsplit('/',1)[1])
        with connect() as c:c.execute('update series set title=?,year=?,category=?,studio=?,score=?,synopsis=? where id=?',(data['title'],data['year'],data['category'],data['studio'],data['score'],data['synopsis'],i))
        self.send_json({'ok':True})
    def do_DELETE(self):
        i=int(self.path.rsplit('/',1)[1])
        with connect() as c:c.execute('delete from series where id=?',(i,))
        self.send_json({'ok':True})
print('Animeverse activo en http://localhost:8000 — Ctrl+C para detener');ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
