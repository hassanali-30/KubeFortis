import tempfile
import unittest
from pathlib import Path

from tools.validate_manifests import load_documents, load_resources


class ManifestShapeTests(unittest.TestCase):
    def test_scalar_resource_document_is_reported_and_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "resource.yaml"
            path.write_text("- not an object\n", encoding="utf-8")
            errors = []

            self.assertEqual(load_documents(path, errors), [])
            self.assertIn("document 1 must be a YAML object", errors[0])

    def test_non_list_resources_are_reported_without_crashing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "kustomization.yaml"
            path.write_text("resources: resource.yaml\n", encoding="utf-8")
            errors = []

            self.assertEqual(load_resources(path, errors), [])
            self.assertEqual(
                errors,
                ["kustomization.yaml: resources must be an array of nonempty file names"],
            )


if __name__ == "__main__":
    unittest.main()
