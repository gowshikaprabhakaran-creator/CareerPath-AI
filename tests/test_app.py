import io
import unittest
import app as career_app

class CareerPathAPITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        career_app.app.config.update(TESTING=True)
        cls.client = career_app.app.test_client()

    def test_homepage_renders(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'CareerPath', response.data)

    def test_health(self):
        self.assertEqual(self.client.get('/api/health').json['status'], 'ok')

    def test_guidance(self):
        response = self.client.post('/api/guidance', json={'interest':'AI & Machine Learning','goal':'Explore research'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json['recommendations'])

    def test_recommendation_and_validation(self):
        good = self.client.post('/api/recommend', json={'skills':['Python','SQL']})
        self.assertEqual(good.status_code, 200)
        self.assertGreater(len(good.json['results']), 0)
        bad = self.client.post('/api/recommend', json={'skills':[]})
        self.assertEqual(bad.status_code, 400)

    def test_roadmap(self):
        good = self.client.post('/api/roadmap', json={'career':'Software Developer'})
        self.assertEqual(good.status_code, 200)
        self.assertGreater(len(good.json['steps']), 0)
        self.assertEqual(self.client.post('/api/roadmap', json={'career':'Unknown'}).status_code, 400)

    def test_resume_txt_upload(self):
        response = self.client.post('/api/resume', data={
            'resume_file': (io.BytesIO(b'Python SQL Projects Education'), 'resume.txt')
        }, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Python', response.json['skills'])

    def test_resume_rejects_unsupported_file(self):
        response = self.client.post('/api/resume', data={
            'resume_file': (io.BytesIO(b'not a doc'), 'resume.docx')
        }, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 400)

    def test_performance_estimation(self):
        response = self.client.post('/api/performance', json={
            'attendance':80, 'assignment':75, 'internal_exam':70, 'study_hours':3
        })
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(response.json['score'], 0)
        self.assertLessEqual(response.json['score'], 100)
        self.assertIn('synthetic', response.json['notice'])

    def test_performance_rejects_out_of_range(self):
        response = self.client.post('/api/performance', json={
            'attendance':120, 'assignment':75, 'internal_exam':70, 'study_hours':3
        })
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
