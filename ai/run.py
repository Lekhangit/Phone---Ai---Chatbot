import os
import subprocess
import time


def run_fastapi():
    os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
    subprocess.Popen(["uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "9999", "--reload"])


if __name__ == "__main__":
    run_fastapi()
    time.sleep(2)

    while True:
        time.sleep(10)
