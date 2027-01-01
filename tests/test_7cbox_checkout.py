import tempfile
import unittest
from pathlib import Path
from tools.prepare_7cbox_checkout import prepare, ROOT, AFE, REMOTE, LOCAL, TRANSLATIONS, verify_translations

class LocalCheckout(unittest.TestCase):
    def test_isolated_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'local'
            entry = prepare(dest)
            self.assertTrue(entry.is_file())
            self.assertEqual((dest / AFE).read_text(), (ROOT / AFE).read_text().replace(REMOTE, LOCAL))
            self.assertIn(REMOTE, (ROOT / AFE).read_text())
            for name in ('esp_afe', 'esp_audio_stack'):
                base = Path('vendor/audio-stack/components') / name
                for p in (ROOT / base).rglob('*'):
                    if p.is_file() and '__pycache__' not in p.parts:
                        self.assertEqual(p.read_bytes(), (dest / p.relative_to(ROOT)).read_bytes())
            self.assertFalse((dest / 'checkout/secrets.yaml').exists())
            with self.assertRaises(ValueError):
                prepare(dest)
    def test_refuse_source_child(self):
        with self.assertRaises(ValueError):
            prepare(ROOT / 'unsafe-local')

    def test_existing_identity_and_invalid_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'local'
            for name in ('bad_name', 'x'*32, '-bad', 'bad-'):
                with self.assertRaises(ValueError):
                    prepare(dest, device_name=name)
            with self.assertRaises(ValueError):
                prepare(dest, friendly_name='${DEVICE_NAME}')
            self.assertFalse(dest.exists())
            entry = prepare(dest, device_name='existing-box', friendly_name='Nappali 7C')
            self.assertIn('  DEVICE_NAME: "existing-box"', entry.read_text())
            self.assertIn('  DEVICE_FRIENDLY_NAME: "Nappali 7C"', entry.read_text())
            self.assertFalse((dest / 'checkout/secrets.yaml').exists())

    def test_dangling_symlink_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'link'
            target = Path(tmp) / 'absent'
            dest.symlink_to(target)
            with self.assertRaises(ValueError):
                prepare(dest)
            self.assertFalse(target.exists())

    def test_remote_audio_and_core_refresh_match(self):
        remote = (ROOT / 'packages/waveshare7cbox.yaml').read_text()
        afe = (ROOT / AFE).read_text()
        for text in (remote, afe):
            self.assertIn('ref: ${GITHUB_REF}', text)
            self.assertIn('refresh: 0s', text)
            self.assertIn('url: https://github.com/mszabo79/homeassistant_espscreen.git', text)
        self.assertEqual(afe, (ROOT / 'screen_manager/app/board_kit' / AFE).read_text())

    def test_translation_resources_and_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / 'local'
            prepare(dest)
            self.assertEqual(verify_translations(ROOT), verify_translations(dest))
            for p in (ROOT / TRANSLATIONS).glob('*.json'):
                self.assertEqual(p.read_bytes(), (dest / TRANSLATIONS / p.name).read_bytes())
            (dest / TRANSLATIONS / 'en.json').unlink()
            with self.assertRaises(ValueError):
                verify_translations(dest)
