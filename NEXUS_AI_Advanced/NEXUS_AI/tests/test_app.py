import os,tempfile,unittest
from unittest.mock import patch
from pathlib import Path
from fastapi.testclient import TestClient
import app

class NexusTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=app.DB; app.DB=Path(self.tmp.name)/'test.db';app.init();self.c=TestClient(app.app);self.h={'X-Nexus-Token':self.c.get('/api/session').json()['token']}
    def tearDown(self):
        self.c.close();app.DB=self.old;self.tmp.cleanup()
    def post(self,path,data): return self.c.post('/api/'+path,json=data,headers=self.h)
    def test_frontend_and_guard(self):
        self.assertEqual(self.c.get('/').status_code,200);self.assertEqual(self.c.post('/api/tasks',json={'title':'x'}).status_code,403)
    def test_task_approval(self):
        r=self.post('chat',{'message':'Add task: Learn Python'});self.assertEqual(r.status_code,200);pid=r.json()['proposal']['id'];self.assertEqual(self.c.get('/api/tasks').json(),[]);self.assertEqual(self.post(f'proposals/{pid}',{'approve':True}).status_code,200);t=self.c.get('/api/tasks').json()[0];self.assertEqual(t['title'],'Learn Python');self.assertEqual(self.post(f'proposals/{pid}',{'approve':True}).status_code,404);self.c.patch('/api/tasks/'+str(t['id']),json={'done':True},headers=self.h);self.assertEqual(self.c.get('/api/tasks').json()[0]['done'],1)
    def test_memory_document_chat(self):
        self.post('memories',{'content':'I prefer Telugu'});r=self.c.post('/api/documents',files={'file':('demo.txt',b'Python is used for machine learning.')},headers=self.h);self.assertEqual(r.status_code,200);self.assertIn('demo.txt',app.retrieve('Python'));with_mock={'message':{'content':'Sample test response'}}
        with patch('app.ollama',return_value=with_mock) as m:
            r=self.post('chat',{'message':'Explain Python from document','agent':'Document'});self.assertEqual(r.status_code,200);self.assertIn('demo.txt',str(m.call_args));self.assertIn('Telugu',str(m.call_args));self.assertEqual(len(self.c.get('/api/history').json()),2)
    def test_offline(self):
        with patch('app.ollama',side_effect=OSError): self.assertEqual(self.post('chat',{'message':'Hello'}).status_code,503)
    def test_reject(self):
        pid=self.post('chat',{'message':'Add task: Demo'}).json()['proposal']['id'];self.post(f'proposals/{pid}',{'approve':False});self.assertEqual(self.c.get('/api/tasks').json(),[])
    def test_route(self): self.assertEqual(app.route('draft email'),'Email');self.assertEqual(app.route('study exam'),'Study')
if __name__=='__main__':unittest.main()
