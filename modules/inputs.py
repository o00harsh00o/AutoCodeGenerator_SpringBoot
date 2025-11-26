def _ask(prompt, default=None):
    if default:
        v = input(f"{prompt} [{default}]: ").strip()
        return v if v else default
    else:
        return input(f"{prompt}: ").strip()

def collect_inputs():
    print("Please provide project inputs (press Enter to accept shown default).")
    group_id = _ask("Package name (groupId)", "com.example")
    artifact_id = _ask("Artifact (artifactId/project folder)", "demoapp")
    app_name = _ask("Application name", artifact_id)
    java_version = _ask("Java version (17/21)", "17")
    print("\nSelect Build Tool: 1) Maven  2) Gradle")
    build_tool = "maven" if _ask("Enter choice", "1") == "1" else "gradle"
    print("\nSelect Database: 1) MySQL  2) PostgreSQL  3) H2")
    db_choice = _ask("Enter choice", "1")
    db_map = {"1": "mysql", "2": "postgresql", "3": "h2"}
    database = db_map.get(db_choice, "mysql")
    enable_security = _ask("Enable Spring Security? (y/n)", "n").lower() == "y"
    enable_jwt = _ask("Add JWT template? (y/n)", "n").lower() == "y"
    enable_swagger = _ask("Enable Swagger (springdoc) in application.yml? (y/n)", "y").lower() == "y"
    enable_mapstruct = _ask("Add MapStruct dependencies? (y/n)", "n").lower() == "y"
    init_git = _ask("Initialize Git repo? (y/n)", "y").lower() == "y"
    return {
        "group_id": group_id,
        "artifact_id": artifact_id,
        "app_name": app_name,
        "java_version": java_version,
        "build_tool": build_tool,
        "database": database,
        "enable_security": enable_security,
        "enable_jwt": enable_jwt,
        "enable_swagger": enable_swagger,
        "enable_mapstruct": enable_mapstruct,
        "init_git": init_git
    }
