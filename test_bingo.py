"""Regression tests; all storage is isolated from the real home directory."""
import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
import bingo as b

CARD = [[1,2,3,4,5],[16,17,18,19,20],[31,32,'FREE',34,35],[46,47,48,49,50],[61,62,63,64,65]]

class BingoTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        p = patch.multiple(b, DATA_DIR=root, SAVE_FILE=root/'saved_games.json', HISTORY_FILE=root/'game_history.json', SETTINGS_FILE=root/'settings.json')
        p.start(); self.addCleanup(p.stop)
        b.apply_settings(b.DEFAULT_SETTINGS)
        self.addCleanup(b.apply_settings, b.DEFAULT_SETTINGS)
        self.output = io.StringIO()
        p = redirect_stdout(self.output); p.__enter__(); self.addCleanup(p.__exit__, None,None,None)

    def caller(self, calls=None):
        return dict(b.new_game('caller'), gametype=1, callednumbers=calls or [])

    def test_ball_pool(self):
        balls=b.get_bingo_numbers(); self.assertEqual(len(set(balls)),75)
        self.assertEqual((balls[0],balls[-1]),('B1','O75'))

    def test_generated_cards(self):
        for _ in range(100): b.validate_card(list(b.create_card()),[])

    def test_all_patterns(self):
        expected=[5,5,2,1,1,1,4]
        for kind,count in enumerate(expected,1):
            patterns=b.winning_patterns(kind); self.assertEqual(len(patterns),count)
            for pattern in patterns:
                marks={CARD[c][r] for c,r in pattern}-{'FREE'}
                with self.subTest(kind=kind,marks=marks):
                    self.assertTrue(b.checkbingo(CARD,marks,kind))
                    self.assertFalse(b.checkbingo(CARD,marks-{next(iter(marks))},kind))

    def test_independent_pattern_examples(self):
        for kind, marks in [(1,{1,2,3,4,5}),(2,{1,16,31,46,61}),(3,{1,17,49,65}),(3,{5,19,47,61}),(4,{v for col in CARD for v in col if v!='FREE'}),(5,{1,5,61,65}),(6,{1,17,49,65,5,19,47,61}),(7,{1,2,16,17})]:
            self.assertTrue(b.checkbingo(CARD,marks,kind))

    def test_mark_validation(self):
        marks=[]; b.marknumber(*CARD,'b1',marks); b.marknumber(*CARD,'B1',marks); b.marknumber(*CARD,'I1',marks)
        self.assertEqual(marks,[1])

    def test_card_id_and_verification(self):
        self.assertEqual(b.card_id(CARD),b.card_id(copy.deepcopy(CARD)))
        self.assertTrue(b.verify_card(CARD,['B1','B2','B3','B4','B5'],1))
        self.assertFalse(b.verify_card(CARD,['B1','B2'],1))
        with self.assertRaises(ValueError): b.verify_card(CARD,['B1'],True)

    def test_bad_cards(self):
        for change in [True,16,'FREE']:
            card=copy.deepcopy(CARD);card[0][0]=change
            with self.assertRaises(ValueError): b.validate_card(card,[])
        with self.assertRaises(ValueError): b.validate_card(CARD,[1,1])

    def test_settings_roundtrip(self):
        settings=dict(b.DEFAULT_SETTINGS,theme='Monochrome',default_cards=4,unicode=False)
        self.assertTrue(b.save_settings(settings)); b.apply_settings(b.DEFAULT_SETTINGS)
        self.assertEqual(b.load_settings(),''); self.assertEqual(b.SETTINGS,settings)
        self.assertTrue(b.show_symbols())

    def test_bad_settings_preserved(self):
        b.SETTINGS_FILE.write_text('{bad'); self.assertTrue(b.load_settings()); self.assertEqual(b.SETTINGS_FILE.read_text(),'{bad')
        with self.assertRaises(ValueError): b.validate_settings({'default_cards':True})

    def test_no_color(self):
        with patch.dict(b.os.environ,{'NO_COLOR':'1'}):
            b.apply_settings(dict(b.DEFAULT_SETTINGS,mark_style='Color only')); self.assertEqual(b.RED,''); self.assertIn('*',b.formatcell(1,[1]))

    def test_ascii_menu(self):
        b.apply_settings(dict(b.DEFAULT_SETTINGS,unicode=False))
        with patch('builtins.input',return_value='6'): self.assertEqual(b.showmenu(),6)
        self.output.getvalue().encode('ascii')

    def test_save_and_resume(self):
        g=self.caller(['B1']);self.assertTrue(b.save_game(g));self.assertEqual(b.read_records(b.SAVE_FILE)[0]['callednumbers'],['B1'])
        with patch('builtins.input',side_effect=['','Q']),patch.object(b.random,'choice',side_effect=lambda xs: xs[0]): b.callnumber(g)
        self.assertEqual(g['callednumbers'],['B1','B2'])

    def test_final_ball_claim(self):
        g=self.caller(b.get_bingo_numbers()[:-1]);
        with patch('builtins.input',side_effect=['','B','']),patch.object(b,'enter_claim',return_value=b.card_id(CARD)) as claim: b.callnumber(g)
        self.assertEqual(len(claim.call_args[0][0]),75);self.assertEqual(len(b.read_records(b.HISTORY_FILE)),1)

    def test_exhaustion_retry(self):
        g=self.caller(b.get_bingo_numbers());
        with patch('builtins.input',side_effect=['','','']),patch.object(b,'finish_game',side_effect=[False,True]) as finish: b.callnumber(g)
        self.assertEqual(finish.call_count,2)

    def test_completion_cleanup_failure(self):
        g=self.caller(['B1']); b.save_game(g); original=b.write_records
        def fail(path, records):
            if path==b.SAVE_FILE: raise OSError('simulated cleanup failure')
            original(path,records)
        with patch.object(b,'write_records',side_effect=fail),patch('builtins.input',return_value=''):
            self.assertTrue(b.finish_game(g,'test'))
        self.assertEqual(b.read_records(b.HISTORY_FILE)[0]['id'],g['id'])
        with patch('builtins.input',return_value=''),patch.object(b,'callnumber') as caller: b.load_game();caller.assert_not_called()

    def test_corrupt_save_not_overwritten(self):
        b.SAVE_FILE.write_text('bad');self.assertFalse(b.save_game(self.caller()));self.assertEqual(b.SAVE_FILE.read_text(),'bad')

    def test_atomic_write_failure(self):
        b.write_records(b.SAVE_FILE,[])
        with self.assertRaises(TypeError): b.write_records(b.SAVE_FILE,object())
        self.assertEqual(json.loads(b.SAVE_FILE.read_text()),[]);self.assertEqual(list(b.DATA_DIR.glob('*.tmp')),[])

    def test_legacy_migration(self):
        g=dict(b.new_game('player'),gametype=1,card=copy.deepcopy(CARD),markednumbers=[1]);b.validate_game(g)
        self.assertEqual(b.player_cards(g)[0]['markednumbers'],[1]);self.assertTrue(b.save_game(g))

    def test_multicard_marking(self):
        card=copy.deepcopy(CARD);card[0][1]=6
        g=dict(b.new_game('player'),gametype=1,cards=[{'card':copy.deepcopy(CARD),'markednumbers':[]},{'card':card,'markednumbers':[]}])
        with patch('builtins.input',side_effect=['B1','N','Q']): b.playcard(g)
        self.assertEqual([c['markednumbers'] for c in b.read_records(b.SAVE_FILE)[0]['cards']],[[1],[1]])

    def test_csv_export(self):
        g=self.caller(['B1']); self.assertTrue(b.finish_game(g,'test'))
        with patch('builtins.input',side_effect=['E','']): b.view_history()
        reports=list(b.DATA_DIR.glob('report-*.csv'));self.assertEqual(len(reports),1);self.assertIn('caller,Vertical,test,1,0',reports[0].read_text())


    def test_release_version_and_logo(self):
        self.assertEqual(b.VERSION, "1.0 RC1")
        b.logo()
        self.assertIn("Version 1.0 RC1", self.output.getvalue())

    def test_legacy_caller_without_pattern(self):
        g = self.caller(['B1'])
        del g['gametype']
        b.validate_game(g)
        self.assertTrue(b.save_game(g))
        self.assertNotIn('gametype', b.read_records(b.SAVE_FILE)[0])

    def test_duplicate_draws_rejected(self):
        with self.assertRaises(ValueError):
            b.validate_game(self.caller(['B1', 'B1']))

    def test_duplicate_cards_rejected(self):
        g = dict(b.new_game('player'), gametype=1, cards=[
            {'card': copy.deepcopy(CARD), 'markednumbers': []},
            {'card': copy.deepcopy(CARD), 'markednumbers': []}])
        with self.assertRaises(ValueError):
            b.validate_game(g)

    def test_partial_legacy_settings(self):
        b.SETTINGS_FILE.write_text('{"default_cards": 3}', encoding='utf-8')
        self.assertEqual(b.load_settings(), '')
        self.assertEqual(b.SETTINGS, dict(b.DEFAULT_SETTINGS, default_cards=3))

    def test_settings_save_failure_preserves_active_preferences(self):
        original = b.SETTINGS.copy()
        with patch.object(b, 'write_records', side_effect=OSError('simulated failure')):
            self.assertFalse(b.save_settings(dict(original, default_cards=4)))
        self.assertEqual(b.SETTINGS, original)

if __name__=='__main__': unittest.main()
