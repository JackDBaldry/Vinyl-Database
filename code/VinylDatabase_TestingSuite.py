#THIS WON'T WORK FROM THIS CELL - IT'S DESIGNED TO BE A .PY FILE

import os
import unittest
import tempfile
from io import StringIO
from contextlib import redirect_stdout
from unittest.mock import patch

import vinyl_database as vdb


class TestVinylDatabase(unittest.TestCase):

    def test_load_albums_missing_file_returns_empty_list(self):
        # Use a filename that doesn't exist
        with tempfile.TemporaryDirectory() as tmpdir:
            missing_path = os.path.join(tmpdir, "does_not_exist.txt")
            albums = vdb.load_albums(missing_path)
            self.assertEqual(albums, [])

    def test_save_then_load_album(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "albums.txt")

            album = {"title": "In Rainbows", "artist": "Radiohead", "year": 2007, "genre": "Alternative"}
            vdb.save_album(path, album)

            loaded = vdb.load_albums(path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["title"], "In Rainbows")
            self.assertEqual(loaded[0]["artist"], "Radiohead")
            self.assertEqual(loaded[0]["year"], 2007)
            self.assertEqual(loaded[0]["genre"], "Alternative")

    def test_load_skips_bad_lines(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "albums.txt")

            # Create a file with mixed good/bad lines
            with open(path, "w", encoding="utf-8") as f:
                f.write("Good Album,Good Artist,1999,Rock\n")     # good
                f.write("Missing fields\n")                      # bad (not 4 parts)
                f.write("Bad Year,Artist,not_a_year,Genre\n")     # bad (year not int)
                f.write("Another One,Someone,2001,Pop\n")         # good

            loaded = vdb.load_albums(path)
            self.assertEqual(len(loaded), 2)
            self.assertEqual(loaded[0]["title"], "Good Album")
            self.assertEqual(loaded[1]["title"], "Another One")

    def test_search_found_prints_details(self):
        albums = [
            {"title": "Rumours", "artist": "Fleetwood Mac", "year": 1977, "genre": "Rock"},
            {"title": "In Rainbows", "artist": "Radiohead", "year": 2007, "genre": "Alternative"},
        ]

        # Mock user input for the search title
        with patch("builtins.input", return_value="in rainbows"):
            output = StringIO()
            with redirect_stdout(output):
                vdb.search_by_title(albums)

        text = output.getvalue().lower()
        self.assertIn("album found", text)
        self.assertIn("title: in rainbows", text)
        self.assertIn("artist: radiohead", text)
        self.assertIn("year: 2007", text)
        self.assertIn("genre: alternative", text)

    def test_search_not_found_prints_message(self):
        albums = [
            {"title": "Rumours", "artist": "Fleetwood Mac", "year": 1977, "genre": "Rock"},
        ]

        with patch("builtins.input", return_value="nonexistent album"):
            output = StringIO()
            with redirect_stdout(output):
                vdb.search_by_title(albums)

        text = output.getvalue().lower()
        self.assertIn("album not found", text)


if __name__ == "__main__":
    unittest.main()
