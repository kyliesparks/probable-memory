import unittest

from notes import find_notes


class FindNotesTests(unittest.TestCase):
    def test_finds_notes_containing_the_query(self):
        self.assertEqual(
            find_notes("branch"),
            ["Create a branch for each change."],
        )
