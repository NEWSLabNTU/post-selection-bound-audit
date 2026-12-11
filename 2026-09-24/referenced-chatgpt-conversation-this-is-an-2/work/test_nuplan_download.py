import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

module_path = Path(__file__).resolve().parents[1] / "outputs/nuplan_download_v1/nuplan_download.py"
spec = importlib.util.spec_from_file_location("nuplan_download", module_path)
download = importlib.util.module_from_spec(spec)
spec.loader.exec_module(download)


def archive_bytes():
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        archive.writestr("trainval/test.db", b"test database bytes")
    return stream.getvalue()


class FakeResponse:
    def __init__(self, payload, status=206):
        self.payload = payload
        self.status = status
        self.headers = {"Content-Range": "bytes 0-3/%s" % len(payload), "ETag": '"object1"',
                        "Last-Modified": "fixed", "Content-Length": str(len(payload))}
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self, count): return self.payload[:count]
    def geturl(self): return "https://example.org/val.zip?secret=not_logged"


class DownloadTests(unittest.TestCase):
    url = "https://example.org/val.zip?secret=not_logged"

    def test_probe_accepts_zip_and_returns_only_object_metadata(self):
        data = archive_bytes()
        with patch.object(download, "urlopen", return_value=FakeResponse(data)):
            remote = download.probe(self.url)
        self.assertEqual(remote["bytes"], len(data))
        self.assertNotIn("secret", json.dumps(remote))

    def test_html_or_wrong_range_is_rejected(self):
        with patch.object(download, "urlopen", return_value=FakeResponse(b"<!DOCTYPE html>")):
            with self.assertRaisesRegex(download.DownloadError, "did not return ZIP"):
                download.probe(self.url)
        response = FakeResponse(archive_bytes())
        response.headers["Content-Range"] = "bytes 10-13/1000"
        with patch.object(download, "urlopen", return_value=response):
            with self.assertRaisesRegex(download.DownloadError, "byte-range"):
                download.probe(self.url)

    def test_zip_metadata_requires_db_and_does_not_extract(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "test.zip"
            archive.write_bytes(archive_bytes())
            summary = download.inspect_zip(archive, root)
            self.assertEqual(summary["database_files_in_zip"], 1)
            self.assertFalse(summary["extraction_performed"])
            self.assertFalse(summary["full_crc_test_performed"])
            self.assertFalse((root / "trainval").exists())
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("sensor.jpg", b"image")
            with self.assertRaisesRegex(download.DownloadError, "no .db"):
                download.inspect_zip(archive, root)

    def fake_fcntl(self):
        return SimpleNamespace(LOCK_EX=1, LOCK_NB=2, flock=lambda *args: None)

    def test_download_and_resume_preserve_source_and_do_not_log_secret(self):
        data = archive_bytes()
        remote = {"host": "example.org", "bytes": len(data), "etag": '"object1"', "last_modified": "fixed"}
        for resume in (False, True):
            with self.subTest(resume=resume), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                folder = root / "archives"
                folder.mkdir()
                partial = folder / "nuplan_v1.1_val.zip.part"
                if resume:
                    partial.write_bytes(data[:20])
                    download.write_json(root / "download_request.json", remote)
                def fake_curl(command, **kwargs):
                    self.assertNotIn("nuplan_val_url", kwargs["env"])
                    Path(command[command.index("--output") + 1]).write_bytes(data)
                    return SimpleNamespace(returncode=0)
                output = io.StringIO()
                with patch.dict(sys.modules, {"fcntl": self.fake_fcntl()}), \
                     patch.dict(download.os.environ, {"nuplan_val_url": self.url}), \
                     patch.object(download, "probe", return_value=remote), \
                     patch.object(download.shutil, "which", return_value="curl"), \
                     patch.object(download.shutil, "disk_usage", return_value=SimpleNamespace(free=150*1024**3)), \
                     patch.object(download.subprocess, "run", side_effect=fake_curl), \
                     contextlib.redirect_stdout(output):
                    download.run(root)
                self.assertEqual((folder / "nuplan_v1.1_val.zip").read_bytes(), data)
                self.assertFalse(partial.exists())
                self.assertEqual((root / "download.exitcode").read_text().strip(), "0")
                self.assertNotIn("not_logged", output.getvalue())
                for name in ("download_request.json", "download_summary.json"):
                    self.assertNotIn("not_logged", (root / name).read_text())

    def test_remote_identity_change_preserves_partial(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "archives").mkdir()
            partial = root / "archives/nuplan_v1.1_val.zip.part"
            partial.write_bytes(b"preserve")
            old = {"host": "example.org", "bytes": 1000, "etag": "old", "last_modified": "same"}
            new = dict(old, etag="new")
            download.write_json(root / "download_request.json", old)
            with patch.dict(sys.modules, {"fcntl": self.fake_fcntl()}), \
                 patch.dict(download.os.environ, {"nuplan_val_url": self.url}), \
                 patch.object(download, "probe", return_value=new), \
                 patch.object(download.shutil, "which", return_value="curl"), \
                 patch.object(download.subprocess, "run") as curl:
                with self.assertRaisesRegex(download.DownloadError, "identity changed"):
                    download.run(root)
            self.assertEqual(partial.read_bytes(), b"preserve")
            curl.assert_not_called()

    def test_insufficient_space_does_not_start_curl(self):
        with tempfile.TemporaryDirectory() as tmp:
            remote = {"host": "example.org", "bytes": 90*1024**3, "etag": "same", "last_modified": "same"}
            with patch.dict(sys.modules, {"fcntl": self.fake_fcntl()}), \
                 patch.dict(download.os.environ, {"nuplan_val_url": self.url}), \
                 patch.object(download, "probe", return_value=remote), \
                 patch.object(download.shutil, "which", return_value="curl"), \
                 patch.object(download.shutil, "disk_usage", return_value=SimpleNamespace(free=50*1024**3)), \
                 patch.object(download.subprocess, "run") as curl:
                with self.assertRaisesRegex(download.DownloadError, "Insufficient free space"):
                    download.run(Path(tmp))
            curl.assert_not_called()


if __name__ == "__main__":
    unittest.main()
