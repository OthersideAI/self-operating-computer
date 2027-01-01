"""Regression tests for issue #177 (pkg_resources import removed).

Run with: python -m unittest discover -s tests
"""
import ast
import os
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APIS_PATH = os.path.join(REPO_ROOT, "operate", "models", "apis.py")
WEIGHTS_PATH = os.path.join(REPO_ROOT, "operate", "models", "weights", "best.pt")


class PkgResourcesRemovalTest(unittest.TestCase):
    def test_apis_does_not_import_pkg_resources(self):
        with open(APIS_PATH, encoding="utf-8") as apis_file:
            tree = ast.parse(apis_file.read(), filename=APIS_PATH)
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertNotIn("pkg_resources", imported)

    def test_weights_file_sits_beside_models_module(self):
        self.assertTrue(
            os.path.isfile(WEIGHTS_PATH),
            "operate/models/weights/best.pt must exist next to operate/models/apis.py",
        )


if __name__ == "__main__":
    unittest.main()
