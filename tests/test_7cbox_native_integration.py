"""Offline native discovery and profile regression; no network or device access."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'screen_manager/app'))
import core
from core.discovery import discover_screens
from core.installation import installation_yaml
from core import release
import firmware
from board_7cbox_source import SOURCE, REVISION
from firmware.profile_yaml import profile_meta

class Native7CBox(unittest.TestCase):
    def test_discovery(self):
        registry = [dict(entity_id='text.test_tile_settings', platform='esphome', original_name='Tile settings', device_id='d'),
                    dict(entity_id='sensor.test_board', platform='esphome', original_name='Screen board', device_id='d')]
        states = {'text.test_tile_settings': {'state':'ready'}, 'sensor.test_board': {'state':'waveshare7cbox'}}
        screen, = discover_screens(registry, states, [{'id':'d','name':'Test'}], [])
        self.assertEqual(core.board_of(screen), 'waveshare7cbox')
        shape = core.SHAPES['waveshare7cbox']
        self.assertEqual((shape['width'], shape['height']), (800,480))
        self.assertEqual(shape['catalog']['inch'], 7.0)
        self.assertEqual(shape['catalog']['touch'], 'GT911')

    def test_version_gate(self):
        self.assertNotIn('waveshare7cbox', firmware.offered('2026.11.1'))
        self.assertIn('waveshare7cbox', firmware.offered('2026.11.2'))

    def test_native_profile_release(self):
        old_channel, old_version = release.channel(), release.app_version()
        try:
            release.set_channel('main'); release.set_version('99.0.0')
            profile = installation_yaml(dict(board='waveshare7cbox', name='test-box', friendly_name='Test box'))
            self.assertIn('files: [packages/waveshare7cbox.yaml]', profile)
            self.assertIn(f'url: {SOURCE}', profile)
            self.assertIn(f'ref: {REVISION}', profile)
            self.assertIn(f'GITHUB_REF: "{REVISION}"', profile)
            self.assertEqual(profile_meta(profile)['package'], 'packages/waveshare7cbox.yaml')
            self.assertTrue(profile_meta(profile)['screen'])
            other = installation_yaml(dict(board='cyd', name='test-cyd', friendly_name='Test CYD'))
            self.assertIn('ref: screens-v99.0.0', other)
            self.assertIn('url: https://github.com/MaxGramser/homeassistant_espscreen', other)
            self.assertFalse(profile_meta(profile.replace(SOURCE, SOURCE + '-other'))['screen'])
            self.assertFalse(profile_meta(profile.replace('packages/waveshare7cbox.yaml', 'packages/cyd.yaml'))['screen'])
        finally:
            release.set_channel(old_channel); release.set_version(old_version)

    def test_other_boards_version_gate_unchanged(self):
        expected = [key for key in core.BOARD_KEYS if key != 'waveshare7cbox']
        self.assertEqual(list(firmware.offered('2026.11.1')), expected)
        self.assertEqual(list(firmware.offered('2026.11.2')), list(core.BOARD_KEYS))

    def test_validated_default_revision(self):
        self.assertEqual(REVISION, '3e91ee76b02fb43e92af11fb6578decc4a74ae4c')

    def test_existing_box_pin_survives_upstream_release_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            manager = firmware.Firmware(directory, directory)
            profile = installation_yaml(dict(board='waveshare7cbox', name='test-box', friendly_name='Test box'))
            path = Path(directory) / 'test-box.yaml'
            for revision in (REVISION, '9994b4d8a2dd31d894ded90d9ef5bd142824961c'):
                original = profile.replace(REVISION, revision)
                path.write_text(original)
                for branch in ('main', 'dev', 'screens-v99.0.0'):
                    self.assertFalse(manager.set_branch(path.name, branch))
                    self.assertEqual(path.read_text(), original)
                self.assertTrue(manager.set_language(path.name, 'hu'))
                self.assertIn(f'ref: {revision}', path.read_text())
                self.assertIn(f'GITHUB_REF: "{revision}"', path.read_text())
