import io
import tempfile
import unittest
from unittest.mock import patch

import app as app_module
import pandas as pd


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


class InteractiveVisualizationTests(unittest.TestCase):
    def setUp(self):
        self.previous_df = app_module.df
        self.previous_filename = app_module.filename
        app_module.app.config["TESTING"] = True
        self.client = app_module.app.test_client()

    def tearDown(self):
        app_module.df = self.previous_df
        app_module.filename = self.previous_filename

    def test_scatter_plot_response_includes_bokeh_resources(self):
        app_module.df = pd.DataFrame({
            "hours": [1, 2, 3],
            "score": [70, 80, 90],
        })
        app_module.filename = "scores.csv"

        response = self.client.post(
            "/bokeh",
            data={"x_column": "hours", "y_column": "score"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"bokeh-", response.data)
        self.assertIn(b"Interactive Scatter Plot", response.data)
        self.assertIn(b"data-root-id", response.data)

    def test_scatter_plot_shows_message_without_two_numeric_columns(self):
        app_module.df = pd.DataFrame({"category": ["a", "b"]})
        app_module.filename = "categories.csv"

        response = self.client.get("/bokeh")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Not enough numerical columns", response.data)
