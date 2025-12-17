import os
from minioo.minio_client import (
    create_bucket_if_not_exists,
    upload_file,
    download_file,
    delete_file
)

BUCKET = "files"
TEST_FILE = "test.txt"

def test_minio_cycle():
    with open(TEST_FILE, "w") as f:
        f.write("Hello MinIO")

    create_bucket_if_not_exists(BUCKET)

    upload_file(BUCKET, TEST_FILE, TEST_FILE)
    assert os.path.exists(TEST_FILE)

    download_path = "download_test.txt"
    download_file(BUCKET, TEST_FILE, download_path)
    assert os.path.exists(download_path)

    delete_file(BUCKET, TEST_FILE)

    os.remove(TEST_FILE)
    os.remove(download_path)
