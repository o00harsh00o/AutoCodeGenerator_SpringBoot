# SpringBoot-AutoGenerator

Lightweight Python service that scaffolds Spring Boot projects with a few helpful enhancements (package structure, sample controllers/services/entities, optional Swagger support and DB dependencies). Uses Spring Initializr as a base and applies project-specific wiring afterwards.

## Features
- Download a Spring Boot starter from start.spring.io
- Create Java package layout (config, controller, service, repository, entity, dto, exception, common)
- Create starter classes:
  - Application class (optional OpenAPI annotations when Swagger enabled)
  - HealthController
  - Sample User entity/DTO/repository/service/controller
  - GlobalExceptionHandler
- Optionally add database and security dependencies (MySQL, PostgreSQL, H2, Spring Security)
- Optionally enable Swagger/OpenAPI annotations and application.yml entries

## Requirements
- Python 3.8+
- Windows (tested)
- pip packages:
  - requests

Install dependencies:
    python -m venv venv
    venv\Scripts\activate
    pip install requests

(If a requirements.txt is added: pip install -r requirements.txt)

## Quick start
1. Prepare a working directory for the generated project (project_root).
2. Call the generator function (examples below) or run the generator CLI (if provided).

Example usage (from a script or REPL):
```python
from modules.initializr import download_and_extract
from modules.folder_structure import create_package_structure, create_common_starters

project_root = r"C:\path\to\workspace"
group_id = "com.example"
artifact_id = "myapp"
app_name = "MyApp"
java_version = "17"
build_tool = "maven"          # or "gradle"
database = "mysql"           # mysql | postgresql | h2
enable_security = False
enable_swagger = True

# download base project
project_path = download_and_extract(group_id, artifact_id, app_name, java_version, build_tool, database, enable_security, project_root)

# create package folders and starter files
create_package_structure(project_path, group_id, artifact_id)
create_common_starters(project_path, group_id, artifact_id, app_name, enable_swagger)
```

## Configuration options
- group_id, artifact_id — package coordinates used for Java package names and project metadata
- java_version — Java target version sent to Spring Initializr
- build_tool — "maven" or "gradle"
- database — one of: "mysql", "postgresql", "h2"
- enable_security — add Spring Security dependency
- enable_swagger — include OpenAPI annotations and application.yml swagger config

## Notes & Caveats
- The generator uses string manipulation for some file edits; complex POM files or unusual formatting may require using an XML parser to avoid duplicates or formatting issues.
- If a file with the same path already exists, utilities currently overwrite files — back up important projects before running.
- Network access is required to download from start.spring.io.

## Project layout (generated)
- src/main/java/{group_id}/{artifact_id}/
  - config/
  - controller/
  - service/
  - repository/
  - entity/
  - dto/
  - exception/
  - common/
- src/main/resources/
  - application.yml
  - static/
- pom.xml (or build.gradle) from Spring Initializr

## Contributing
- Open issues or PRs for bug fixes and feature requests.
- Prefer small, focused changes and include tests where practical.

## License
Add an appropriate license file to the repository (e.g., MIT, Apache-2.0).