"""
Unit tests for DRACO dataset utilities.
"""

import json
import os
import sys
import tempfile
import unittest
from io import StringIO
from unittest.mock import MagicMock, patch

# Mock the datasets module before importing download_dataset
sys.modules["datasets"] = MagicMock()

from download_dataset import download_draco
from explore_dataset import analyze_dataset, load_local_data


class TestDownloadDraco(unittest.TestCase):
    """Tests for the download_draco function."""

    @patch("download_dataset.load_dataset")
    def test_download_draco_saves_json_files(self, mock_load_dataset):
        """Test that download_draco successfully downloads data and saves it as JSON files."""
        # Mock dataset with a 'test' split
        mock_data = [
            {"id": "1", "domain": "Technology", "problem": "Test problem 1"},
            {"id": "2", "domain": "Finance", "problem": "Test problem 2"},
        ]
        mock_split = MagicMock()
        mock_split.__iter__ = lambda self: iter(mock_data)
        mock_split.__len__ = lambda self: len(mock_data)

        mock_dataset = MagicMock()
        mock_dataset.keys.return_value = ["test"]
        mock_dataset.__getitem__ = lambda self, key: mock_split
        mock_load_dataset.return_value = mock_dataset

        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                result = download_draco()

                # Verify file was created
                output_path = os.path.join(tmpdir, "data", "draco_test.json")
                self.assertTrue(os.path.exists(output_path))

                # Verify content
                with open(output_path, "r", encoding="utf-8") as f:
                    saved_data = json.load(f)
                self.assertEqual(len(saved_data), 2)
                self.assertEqual(saved_data[0]["id"], "1")
                self.assertEqual(saved_data[1]["domain"], "Finance")
            finally:
                os.chdir(original_cwd)

    @patch("download_dataset.load_dataset")
    def test_download_draco_creates_data_directory(self, mock_load_dataset):
        """Test that download_draco creates the 'data' directory if it doesn't exist."""
        mock_dataset = MagicMock()
        mock_dataset.keys.return_value = []
        mock_load_dataset.return_value = mock_dataset

        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                data_dir = os.path.join(tmpdir, "data")
                self.assertFalse(os.path.exists(data_dir))

                download_draco()

                self.assertTrue(os.path.exists(data_dir))
                self.assertTrue(os.path.isdir(data_dir))
            finally:
                os.chdir(original_cwd)


class TestLoadLocalData(unittest.TestCase):
    """Tests for the load_local_data function."""

    def test_load_json_file(self):
        """Test that load_local_data correctly loads data from a .json file."""
        test_data = [
            {"id": "1", "domain": "Medicine", "problem": "Medical problem"},
            {"id": "2", "domain": "Law", "problem": "Legal problem"},
        ]

        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                # Create data directory and JSON file
                data_dir = os.path.join(tmpdir, "data")
                os.makedirs(data_dir)
                json_path = os.path.join(data_dir, "draco_test.json")
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(test_data, f)

                result = load_local_data()

                self.assertIsNotNone(result)
                self.assertEqual(len(result), 2)
                self.assertEqual(result[0]["id"], "1")
                self.assertEqual(result[1]["domain"], "Law")
            finally:
                os.chdir(original_cwd)

    def test_load_jsonl_file(self):
        """Test that load_local_data correctly loads data from a .jsonl file."""
        test_data = [
            {"id": "1", "domain": "Academic", "problem": "Research problem"},
            {"id": "2", "domain": "Technology", "problem": "Tech problem"},
            {"id": "3", "domain": "Finance", "problem": "Finance problem"},
        ]

        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                # Create data directory and JSONL file
                data_dir = os.path.join(tmpdir, "data")
                os.makedirs(data_dir)
                jsonl_path = os.path.join(data_dir, "test.jsonl")
                with open(jsonl_path, "w", encoding="utf-8") as f:
                    for item in test_data:
                        f.write(json.dumps(item) + "\n")

                result = load_local_data()

                self.assertIsNotNone(result)
                self.assertEqual(len(result), 3)
                self.assertEqual(result[0]["domain"], "Academic")
                self.assertEqual(result[2]["id"], "3")
            finally:
                os.chdir(original_cwd)

    def test_load_local_data_returns_none_when_no_files(self):
        """Test that load_local_data returns None when no data files exist."""
        with tempfile.TemporaryDirectory() as tmpdir:
            original_cwd = os.getcwd()
            os.chdir(tmpdir)
            try:
                result = load_local_data()
                self.assertIsNone(result)
            finally:
                os.chdir(original_cwd)


class TestAnalyzeDataset(unittest.TestCase):
    """Tests for the analyze_dataset function."""

    def test_analyze_dataset_domain_distribution(self):
        """Test that analyze_dataset correctly calculates and displays domain distribution."""
        test_data = [
            {"id": "1", "domain": "Technology", "problem": "Problem 1"},
            {"id": "2", "domain": "Technology", "problem": "Problem 2"},
            {"id": "3", "domain": "Finance", "problem": "Problem 3"},
            {"id": "4", "domain": "Medicine", "problem": "Problem 4"},
            {"id": "5", "domain": "Technology", "problem": "Problem 5"},
        ]

        # Capture stdout to verify output
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            analyze_dataset(test_data)
            output = mock_stdout.getvalue()

        # Verify total count is displayed
        self.assertIn("Total tasks: 5", output)

        # Verify domain distribution header
        self.assertIn("Domain Distribution:", output)

        # Verify all domains are listed
        self.assertIn("Technology", output)
        self.assertIn("Finance", output)
        self.assertIn("Medicine", output)

        # Verify counts are displayed (Technology should have 3)
        self.assertIn("3", output)

    def test_analyze_dataset_with_unknown_domain(self):
        """Test that analyze_dataset handles items without a domain field."""
        test_data = [
            {"id": "1", "problem": "Problem without domain"},
            {"id": "2", "domain": "Finance", "problem": "Problem 2"},
        ]

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            analyze_dataset(test_data)
            output = mock_stdout.getvalue()

        self.assertIn("Unknown", output)
        self.assertIn("Finance", output)


if __name__ == "__main__":
    unittest.main()
