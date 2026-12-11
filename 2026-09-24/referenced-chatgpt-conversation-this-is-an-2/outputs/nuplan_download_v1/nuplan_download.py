"""Download the user-selected nuPlan ZIP using stdlib and curl; no extraction/GPU."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
import zipfile


class DownloadError(Exception):
    pass


class DownloadBusy(DownloadError):
    pass


def write_json(path, data):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def probe(url):
    parts = urlsplit(url)
    if (parts.scheme != "https" or not parts.hostname or parts.username or parts.password
            or any(char.isspace() for char in url) or any(ord(char) < 32 for char in url)):
        raise DownloadError("Please supply a complete HTTPS ZIP download link, without whitespace.")
    try:
        request = Request(url, headers={"Range": "bytes=0-3", "Accept-Encoding": "identity"})
        with urlopen(request, timeout=45) as response:
            if urlsplit(response.geturl()).scheme != "https":
                raise DownloadError("The download redirected to a non-HTTPS address.")
            if response.read(4) != b"PK\x03\x04":
                raise DownloadError("The link did not return ZIP data. Copy the actual database ZIP link, not the login/download page.")
            status = response.status
            if status == 206:
                content_range = response.headers.get("Content-Range", "")
                if not content_range.startswith("bytes 0-3/"):
                    raise DownloadError("Unexpected HTTP byte-range response.")
                total_text = content_range.split("/")[-1]
            elif status == 200:
                total_text = response.headers.get("Content-Length", "")
            else:
                raise DownloadError("Unexpected HTTP status: %s" % status)
            total = int(total_text) if total_text.isdigit() else None
            return {"host": parts.hostname, "bytes": total,
                    "etag": response.headers.get("ETag"),
                    "last_modified": response.headers.get("Last-Modified")}
    except HTTPError as exc:
        raise DownloadError("HTTP %s: the link may be expired or require authorization; copy a fresh actual ZIP link." % exc.code) from None
    except URLError:
        raise DownloadError("Could not connect to the download service; check connectivity or try the other official mirror.") from None


def inspect_zip(path, root):
    try:
        with zipfile.ZipFile(path) as archive:
            entries = archive.infolist()
            db_entries = [entry for entry in entries if not entry.is_dir() and entry.filename.lower().endswith(".db")]
            if not db_entries:
                raise DownloadError("The ZIP contains no .db files. Confirm the selected database download item.")
            declared_all = sum(entry.file_size for entry in entries)
            declared_db = sum(entry.file_size for entry in db_entries)
    except (zipfile.BadZipFile, OSError):
        raise DownloadError("ZIP directory could not be read; preserve the file and inspect the download failure.") from None
    free = shutil.disk_usage(root).free
    return {"archive": str(path), "archive_bytes": path.stat().st_size,
            "database_files_in_zip": len(db_entries),
            "declared_uncompressed_database_bytes": declared_db,
            "declared_uncompressed_all_bytes": declared_all,
            "free_bytes_after_download": free,
            "extraction_reserve_bytes": 10 * 1024**3,
            "space_for_full_extraction_with_reserve": free >= declared_all + 10 * 1024**3,
            "zip_directory_readable": True, "full_crc_test_performed": False,
            "extraction_performed": False, "dataset_release_verified": False,
            "requested_source": "nuPlan v1.1 Val database ZIP, selected by user",
            "note": "ZIP entry sizes are declared metadata. No DB/log identity or scene eligibility audit has been performed."}


def run(root):
    root.mkdir(parents=True, exist_ok=True)
    archives = root / "archives"
    archives.mkdir(exist_ok=True)
    # Linux-only lock. This script is intended for the new Ubuntu server.
    import fcntl
    with (root / "download.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise DownloadBusy("Another download process holds the lock; do not start a second writer.") from None
        (root / "download.exitcode").unlink(missing_ok=True)
        destination = archives / "nuplan_v1.1_val.zip"
        partial = archives / "nuplan_v1.1_val.zip.part"
        if destination.exists():
            summary = inspect_zip(destination, root)
            print("Existing ZIP preserved; checking its directory only.", flush=True)
        else:
            url = os.environ.pop("nuplan_val_url", "").strip()
            if not url:
                raise DownloadError("Download URL environment variable is empty. Paste the actual ZIP link using read -s.")
            if shutil.which("curl") is None:
                raise DownloadError("curl is not installed.")
            remote = probe(url)
            request_path = root / "download_request.json"
            offset = partial.stat().st_size if partial.exists() else 0
            if offset:
                if not request_path.exists():
                    raise DownloadError("An existing partial file has no source record; preserve it and inspect before resuming.")
                previous = json.loads(request_path.read_text(encoding="utf-8"))
                # Signed query strings are not stored. Object identity must stay fixed.
                for field in ("bytes", "etag", "last_modified"):
                    if previous.get(field) != remote.get(field):
                        raise DownloadError("Remote object identity changed; the existing partial file was preserved.")
                if not remote["etag"] and not remote["last_modified"]:
                    raise DownloadError("Remote object has no identity marker; cannot automatically certify a resume.")
            total = remote["bytes"]
            if total is None:
                raise DownloadError("The remote ZIP size could not be determined; inspect before starting a large download.")
            if offset > total:
                raise DownloadError("Partial file exceeds remote size; preserve it and inspect.")
            free = shutil.disk_usage(root).free
            if free < total - offset + 2 * 1024**3:
                raise DownloadError("Insufficient free space for the remaining ZIP plus 2 GiB reserve; expand the data disk.")
            write_json(request_path, dict(remote, recorded_utc=datetime.now(timezone.utc).isoformat()))
            print("Remote ZIP: %.2f GiB | resume offset: %.2f GiB | free: %.2f GiB" %
                  (total / 1024**3, offset / 1024**3, free / 1024**3), flush=True)
            print("Download started. Progress: inspect the .zip.part file size in another terminal.", flush=True)
            process = subprocess.run([
                "curl", "--fail", "--location", "--proto", "=https", "--proto-redir", "=https",
                "--continue-at", "-", "--retry", "5", "--retry-delay", "10",
                "--connect-timeout", "30", "--speed-time", "180", "--speed-limit", "1024",
                "--silent", "--show-error", "--output", str(partial), url],
                env=dict(os.environ))
            if process.returncode:
                raise DownloadError("curl exit code %s; partial file preserved. Copy a fresh link and rerun to resume." % process.returncode)
            if partial.stat().st_size != total:
                raise DownloadError("Downloaded size differs from the source record; partial file preserved.")
            summary = inspect_zip(partial, root)
            partial.replace(destination)
            summary["archive"] = str(destination)
        write_json(root / "download_summary.json", summary)
        print("Download complete; ZIP directory readable (%s database files)." % summary["database_files_in_zip"], flush=True)
        print("Declared unpacked size: %.2f GiB | free: %.2f GiB" %
              (summary["declared_uncompressed_all_bytes"] / 1024**3,
               summary["free_bytes_after_download"] / 1024**3), flush=True)
        print("Space for full extraction plus 10 GiB reserve:", summary["space_for_full_extraction_with_reserve"], flush=True)
        print("No extraction or model inference was performed. Summary:", root / "download_summary.json", flush=True)
        (root / "download.exitcode").write_text("0\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default="/root/autodl-tmp/nuplan_confirmation_v1_1")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    print("nuPlan database download helper starting; no GPU or training.", flush=True)
    try:
        run(root)
    except Exception as exc:
        message = str(exc) if isinstance(exc, DownloadError) else "Unexpected %s; download link was not printed." % type(exc).__name__
        print("Stopped:", message, flush=True)
        if root.is_dir() and not isinstance(exc, DownloadBusy):
            (root / "download.exitcode").write_text("1\n", encoding="utf-8")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
