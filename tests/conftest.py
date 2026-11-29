"""Isolate imports that initialize OHPA storage before any test module loads."""
import atexit
import os
import tempfile

_test_storage = tempfile.TemporaryDirectory(prefix="ohpa-test-")
os.environ["DATA_DIR"] = _test_storage.name
atexit.register(_test_storage.cleanup)
