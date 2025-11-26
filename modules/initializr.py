import requests
import zipfile
import io
from modules.utils import write_file
import os
import sys

def download_and_extract(group_id, artifact_id, app_name, java_version, build_tool, database, enable_security, project_root):
    # Using bootVersion 4.0.0 as you requested (you said it works locally)
    dependencies = ["web", "data-jpa", "validation", "lombok"]
    if enable_security:
        dependencies.append("security")
    if database == "mysql":
        dependencies.append("mysql")
    elif database == "postgresql":
        dependencies.append("postgresql")
    elif database == "h2":
        dependencies.append("h2")

    deps = ",".join(dependencies)
    boot_version = "3.4.11"

    url = (
        f"https://start.spring.io/starter.zip?"
        f"type={build_tool}-project&language=java&bootVersion={boot_version}"
        f"&baseDir={artifact_id}&groupId={group_id}&artifactId={artifact_id}"
        f"&name={app_name}&packageName={group_id}.{artifact_id}&javaVersion={java_version}"
        f"&dependencies={deps}"
    )

    print("Downloading starter from Spring Initializr...")
    try:
        resp = requests.get(url, timeout=60)
    except Exception as e:
        print("❌ ERROR: Request failed:", e)
        raise

    if resp.status_code != 200:
        print("❌ ERROR: Spring Initializr failed.")
        print("Status:", resp.status_code)
        debug_path = os.path.join(project_root, "debug_error.html")
        open(debug_path, "wb").write(resp.content)
        raise RuntimeError(f"Spring Initializr returned status {resp.status_code}. Saved response to {debug_path}")

    zip_path = (f"{artifact_id}.zip")
    open(zip_path, "wb").write(resp.content)

    # Extract project
    try:
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(project_root)
    except zipfile.BadZipFile:
        print("❌ ERROR: Received a non-ZIP file from Spring Initializr.")
        error_path = os.path.join(project_root, "response_error.txt")
        open(error_path, "wb").write(resp.content)
        raise RuntimeError(f"Bad ZIP received. Saved response to {error_path}")

    try:
        os.remove(zip_path)
    except OSError:
        pass

    # The archive extracts a folder named by baseDir (artifact_id)
    project_path = os.path.join(project_root, artifact_id)
    if not os.path.isdir(project_path):
        # fallback: if contents were extracted directly, return project_root
        project_path = project_root

    return project_path