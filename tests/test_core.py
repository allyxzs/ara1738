import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from golf_handicap.core import analyze, DEMO, differential, counted, grafico_svg
from golf_handicap.web import PAGINA
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo(self):
        r = analyze(DEMO)
        self.assertEqual(r["metrics"]["m2"], "10"); self.assertEqual(len(r["rows"]), 10)
        self.assertTrue(10 < float(r["metrics"]["m1"]) < 16, r["metrics"])
    def test_differential_formula(self):
        self.assertAlmostEqual(differential({"score": 85, "courseRating": 71.0, "slope": 113}), 14.0)
    def test_counted_table(self):
        self.assertEqual(counted(20), 8); self.assertEqual(counted(10), 3); self.assertEqual(counted(3), 1)
    def test_validation(self):
        with self.assertRaises(ValueError): analyze({"rounds": DEMO["rounds"][:2]})
        bad = json.loads(json.dumps(DEMO)); bad["rounds"][0]["slope"] = 300
        with self.assertRaises(ValueError): analyze(bad)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("#22d3ee", grafico_svg())
class I18n(unittest.TestCase):
    def test_page_trilingual(self):
        for s in ['data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1738-lang"]:
            self.assertIn(s, PAGINA)
        for k in ['"tagline"','"runDemo"','"analyze"','"m1"','"limits"']:
            self.assertEqual(PAGINA.count(k + ":"), 3, k)
    def test_readmes_link(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            t = open(os.path.join(ROOT, f), encoding="utf-8").read()
            for l in ["README.md","README.pt-BR.md","README.es.md","assets/demo.gif"]:
                self.assertIn(l, t)
class Server(unittest.TestCase):
    def test_health_demo(self):
        from http.server import ThreadingHTTPServer
        from golf_handicap.server import Handler
        srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            port = srv.server_address[1]
            h = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5))
            self.assertEqual(h, {"ok": True, "agente": "ara1738", "porta": 17380})
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo", timeout=5))
            self.assertIn("headline", d)
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
