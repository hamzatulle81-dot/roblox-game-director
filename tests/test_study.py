"""Exercise the offline comparison against known geometry and failure cases."""
from pathlib import Path
import json
import subprocess
import sys
import unittest
from tools.build import SOURCE

sys.path.insert(0, str(SOURCE/'scripts'))
from screen_study import contrast, intersect, preview, study


class ScreenStudy(unittest.TestCase):
    def setUp(self):
        self.file=SOURCE/'assets/marsh.json'
        self.data=json.loads(self.file.read_text(encoding='utf8'))
        self.controls=list(self.data['variants'].values())[1]
        self.view=self.data['views'][0]

    def test_comparison(self):
        rows=study(self.data)
        self.assertEqual(len(rows),6)
        for a,b in zip(rows[::2],rows[1::2]):
            self.assertTrue(any('4800.0' in s for s in a['issues']))
            self.assertFalse(b['issues'])

    def test_contrast(self):
        self.assertAlmostEqual(contrast('#000000','#ffffff'),21)
        self.assertAlmostEqual(contrast('#f9f9f9','#f9f9f9'),1)
        self.controls[0]['ink']=self.controls[0]['fill']
        self.assertTrue(any('contrast' in i for i in study(self.data)[1]['issues']))

    def test_boundary_contact(self):
        self.assertEqual(intersect([1,2,10,20],[11,2,20,2]),0)
        self.assertEqual(intersect([1,2,10,20],[10,2,20,2]),2)

    def test_insets_and_anchor(self):
        row=study(self.data)[1]
        self.assertEqual(row['boxes']['Track'][0],[570,282,112,52])
        self.assertEqual(row['boxes']['Field log'][0],[38,40,110,48])

    def test_reflow(self):
        self.data['views'][1]['size'][0]=360
        self.assertEqual(study(self.data)[3]['boxes']['Entry saved'][0],[105,117,150,44])

    def test_overlaps_and_out_of_bounds(self):
        self.controls[1]['place']=[0,0,-2,0,80,60]
        issues=study(self.data)[1]['issues']
        self.assertTrue(any('outside' in s for s in issues))
        self.assertTrue(any('overlaps' in s for s in issues))

    def test_distinct_states(self):
        rows=study(self.data)
        self.assertNotIn('Entry saved',rows[1]['boxes'])
        self.assertIn('Entry saved',rows[3]['boxes'])

    def test_invalid_inputs(self):
        for key, v in [('insets',[500,0,500,0]),('size',[float('nan'),12]),('reserve',{'x':[0,0,1,2]})]:
            with self.subTest(key=key):
                old=self.view[key]
                self.view[key]=v
                with self.assertRaises(ValueError):
                    study(self.data)
                self.view[key]=old

    def test_typo_and_duplicate(self):
        self.controls[0]['states']=['Hidden']
        with self.assertRaisesRegex(ValueError,'state'):
            study(self.data)
        del self.controls[0]['states']
        self.controls[0]['id']='Track'
        with self.assertRaisesRegex(ValueError,'Duplicate'):
            study(self.data)

    def test_escape_and_no_remote_requests(self):
        self.controls[0]['id']='<script>alert(1)</script>'
        html=preview('<script>',study(self.data))
        self.assertNotIn('<script>',html)
        self.assertIn('&lt;script&gt;',html)
        self.assertNotIn('src=',html)
        self.controls[0]['ink']='url(#example)'
        with self.assertRaisesRegex(ValueError,'RRGGBB'):
            study(self.data)

    def test_cli_warnings(self):
        result=subprocess.run([sys.executable,SOURCE/'scripts/screen_study.py',self.file,'--strict'],
                              capture_output=True,text=True)
        self.assertEqual(result.returncode,1)
        self.assertEqual(len(result.stdout.splitlines()),6)
