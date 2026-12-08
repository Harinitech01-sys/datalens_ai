import io
import tempfile
import unittest
from unittest.mock import patch

import app as app_module


class UploadTests(unittest.TestCase):
    def setUp(self):
        self.previous_df = app_module.df
        self.previous_filename = app_module.filename
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()
        self.upload_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        app_module.df = self.previous_df
        app_module.filename = self.previous_filename
        self.upload_dir.cleanup()

    def test_upload_makes_trimmed_duplicate_headers_unique(self):
        csv_content = b"score, score,score (2)\n1,2,3\n"

        with patch.object(app_module, "UPLOAD_FOLDER", self.upload_dir.name):
            response = self.client.post(
                "/upload",
                data={
                    "dataset": (
                        io.BytesIO(csv_content),
                        "duplicate-headers.csv",
                    )
                },
                content_type="multipart/form-data",
                follow_redirects=True,
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(app_module.df.columns),
            ["score", "score (3)", "score (2)"],
        )
        self.assertIn(b"Dataset Overview", response.data)
