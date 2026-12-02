import unittest, json, os, threading, http.client
from unittest.mock import patch
from http.server import HTTPServer
from server import Handler, validate

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.data = dict(query="سورة القدر", level="CE2", language="Arabe", type="Fiche pédagogique")
    def test_valid(self):
        self.assertEqual(validate(self.data), self.data)
    def test_invalid(self):
        for key, value in [("query"," "),("query","x"*2001),("level",""),("language",[]),("type","unknown")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(dict(self.data, **{key:value}))
    def test_reference_consent(self):
        with self.assertRaises(ValueError):
            validate(dict(self.data, reference="Texte de référence"))
        self.assertEqual(validate(dict(self.data, reference="Texte", reference_consent=True))["reference_non_verifiee"],"Texte")
        with self.assertRaises(ValueError):
            validate(dict(self.data, reference="x"*4001, reference_consent=True))
    def test_universe(self):
        self.assertEqual(validate(dict(self.data, universe="Franco-arabe public", discipline="القرآن"))["universe"],"Franco-arabe public")
        with self.assertRaises(ValueError):
            validate(dict(self.data, universe="inconnu"))
    def test_local_document(self):
        from extraction import extract
        from retrieval import search
        body=extract("test.txt","سورة القدر\nLeçon de lecture".encode())
        self.assertTrue(search("القدر",[{"title":"test","source":"local","text":body}]))
        with self.assertRaises(ValueError):
            extract("test.exe",b"abc")
    def test_http(self):
        server = HTTPServer(("127.0.0.1",0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        def request(method,path,body=None,origin=None):
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=5)
            headers={"Host":"127.0.0.1:8765","Content-Type":"application/json"}
            if origin: headers["Origin"]=origin
            try:
                c.request(method,path,body,headers)
                r=c.getresponse()
                return r.status,r.read()
            finally: c.close()
        try:
            with patch.dict(os.environ,{"SUNU_ENABLE_PAID_API":"no"}), patch("server.produce") as p:
                self.assertEqual(request("GET","/")[0],200)
                self.assertEqual(request("POST","/api/produce",json.dumps(self.data))[0],503)
                self.assertEqual(request("POST","/api/produce","{}", "https://example.org")[0],403)
                p.assert_not_called()
            with patch.dict(os.environ,{"SUNU_ENABLE_PAID_API":"no"}):
                import io, base64
                from docx import Document
                status,raw=request("POST","/api/export-word",json.dumps({"document":"سورة القدر","sources":["Référence de test"]}))
                self.assertEqual(status,200)
                self.assertIn("سورة القدر",[p.text for p in Document(io.BytesIO(raw)).paragraphs])
                status,raw=request("POST","/api/document-search",json.dumps({"filename":"test.txt","query":"القدر","file":base64.b64encode("سورة القدر".encode()).decode()}))
                self.assertEqual(status,200)
                excerpts = json.loads(raw)["results"]
                self.assertTrue(excerpts)
            with patch.dict(os.environ, {"SUNU_ENABLE_PAID_API": "no"}), patch("server.urllib.request.urlopen") as network:
                query = dict(self.data, universe="Franco-arabe public", discipline="القرآن الكريم",
                             reference=excerpts[0]["excerpt"], reference_consent=False)
                status, raw = request("POST", "/api/local-draft", json.dumps(query))
                self.assertEqual(status, 200)
                draft = json.loads(raw)
                self.assertEqual(draft["mode"], "local")
                self.assertEqual(draft["citations"], [])
                for value in ("سورة القدر", "CE2", "التعليم الفرنسي العربي العمومي", "مقتطف قدّمه المعلم"):
                    self.assertIn(value, draft["document"])
                self.assertTrue(draft["document"].endswith(excerpts[0]["excerpt"]))
                edited = draft["document"] + "\nملحوظة المعلم"
                status, raw = request("POST", "/api/export-word", json.dumps({"document": edited, "sources": []}))
                self.assertEqual(status, 200)
                paragraph = next(p for p in Document(io.BytesIO(raw)).paragraphs if p.text == "ملحوظة المعلم")
                self.assertTrue(paragraph.runs[0].font.rtl)
                self.assertEqual(request("POST", "/api/local-draft", json.dumps(dict(query, language="Anglais")))[0], 400)
                self.assertEqual(request("POST", "/api/local-draft", json.dumps(dict(query, discipline=" ")))[0], 400)
                status, raw = request("POST", "/api/local-draft", json.dumps(dict(query, language="Français", reference="")))
                self.assertEqual(status, 200)
                self.assertIn("Aucun extrait fourni", json.loads(raw)["document"])
                network.assert_not_called()
            with patch.dict(os.environ,{"SUNU_ENABLE_PAID_API":"yes"}), patch("server.produce",return_value={"document":"Test simulé","citations":[],"status":"draft"}) as p:
                self.assertEqual(request("POST","/api/produce","{}")[0],400)
                p.assert_not_called()
                status,raw=request("POST","/api/produce",json.dumps(self.data),"http://127.0.0.1:8765")
                self.assertEqual(status,200)
                self.assertEqual(json.loads(raw)["document"],"Test simulé")
                p.assert_called_once_with(self.data)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
if __name__=="__main__":
    unittest.main()
