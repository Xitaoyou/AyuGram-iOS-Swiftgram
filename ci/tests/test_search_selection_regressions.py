import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UI = ROOT / 'submodules/TelegramUI'


class SearchSelectionRegressions(unittest.TestCase):
    def test_search_navigation_yields_to_selection(self):
        source = (UI / 'Sources/ChatControllerNode.swift').read_text(encoding='utf-8')
        update = source[source.index('var activate = false') - 250:]
        self.assertIn('interfaceState.selectionState == nil', update[:250])

    def test_media_selection_exit_in_both_navigation_sets(self):
        source = (UI / 'Components/PeerInfo/PeerInfoPaneNode/Sources/PeerInfoNavigationButtons.swift').read_text(encoding='utf-8')
        self.assertIn('return (selection, selection)', source)

    def test_search_targets_use_identity(self):
        source = (UI / 'Sources/Chat/ChatControllerLoadDisplayNode.swift').read_text(encoding='utf-8')
        self.assertIn('navigateMessageSearch(.messageId(messageId))', source)
        self.assertIn('to: .id(navigateIndex.id, NavigateToMessageParams', source)
