import csv,unittest
from pathlib import Path
from lens import analyze

class Lens(unittest.TestCase):
    def setUp(self):
        self.rows=list(csv.DictReader(Path('demo.csv').read_text().splitlines()))
    def test_outlier(self):
        r=analyze(self.rows)[5]
        self.assertEqual((r['baseline'],r['multiple'],r['saves_per_1k'],r['status']),(100,8.2,50,'异常增长'))
    def test_groups(self):
        for field in ['author','content_type','platform','age_hours']:
            self.rows[5][field]='42'
            self.assertEqual(analyze(self.rows)[5]['prior'],0)
            self.setUp()
    def test_ties(self):
        self.rows[5]['created_at']=self.rows[4]['created_at']
        self.assertEqual(analyze(self.rows)[5]['prior'],4)
    def test_no_future(self):
        self.assertEqual(analyze(self.rows[::-1])[5]['multiple'],8.2)
    def test_missing(self):
        self.assertIsNone(analyze(self.rows)[6]['saves_per_1k'])
        for r in self.rows:r.pop('age_hours')
        self.assertEqual(analyze(self.rows)[5]['status'],'待复核')
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze(self.rows*2)
    def test_zero(self):
        for r in self.rows[:5]: r.update(views=0,bookmarks=0)
        self.assertEqual(analyze(self.rows)[5]['status'],'基线为零')
    def test_invalid(self):
        for field,value in [('views','-1'),('bookmarks',1000),('created_at','2026-01-01')]:
            with self.assertRaises(ValueError): analyze([{**self.rows[0],field:value}])

    def test_numeric_zero_id(self):
        self.rows[0]['id']=0
        self.assertEqual(len(analyze(self.rows)),7)
    def test_redacted_export(self):
        from lens import export
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as d:
            for item in self.rows:item.update(author='PRIVATE_DEMO',title='<script>demo</script>')
            out=Path(d)/'report'
            export(analyze(self.rows),out)
            for path in out.iterdir():
                content=path.read_text(encoding='utf8')
                self.assertNotIn('PRIVATE_DEMO',content)
                self.assertNotIn('<script>',content)
