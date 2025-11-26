#!/usr/bin/env python3
"""
SpringBootAutoGenerator.py
Main orchestrator for modular Spring Boot project generator.
"""

import os
from modules.inputs import collect_inputs
from modules.initializr import download_and_extract
from modules.folder_structure import create_package_structure, create_common_starters
from modules.yml_writer import write_application_yml
from modules.pom_modifier import patch_pom_dependencies
from modules.logback_writer import write_logback
from modules.jwt_writer import write_jwt_util
from modules.logger_common_generator import create_common_logger
from modules.git_handler import initialize_git_repo
from modules.utils import safe_print

def main():
    safe_print("\n🚀 Spring Boot Microservice Project Generator\n")
    inputs = collect_inputs()

    group_id = inputs["group_id"]
    artifact_id = inputs["artifact_id"]
    app_name = inputs["app_name"]
    java_version = inputs["java_version"]
    build_tool = inputs["build_tool"]
    database = inputs["database"]
    enable_security = inputs["enable_security"]
    enable_jwt = inputs["enable_jwt"]
    enable_swagger = inputs["enable_swagger"]
    enable_mapstruct = inputs["enable_mapstruct"]
    init_git = inputs["init_git"]

    project_root = os.path.abspath(artifact_id)

    # 1. Download starter project
    project_path = download_and_extract(
        group_id=group_id,
        artifact_id=artifact_id,
        app_name=app_name,
        java_version=java_version,
        build_tool=build_tool,
        database=database,
        enable_security=enable_security,
        project_root=project_root
    )

    # 2. Create package folders & basic java classes (entity/dto/repo/service/controller)
    create_package_structure(project_path, group_id, artifact_id)
    create_common_starters(project_path, group_id, artifact_id, app_name, enable_swagger)

    # 3. Write application.yml (includes swagger + logging config)
    write_application_yml(project_path, group_id, artifact_id, database, enable_swagger)

    # 4. Patch pom.xml (add jackson, slf4j etc.) and optionally mapstruct or swagger dependency
    patch_pom_dependencies(project_path, enable_swagger, enable_mapstruct)

    # 5. Write logback-spring.xml that prints everything to console, but files only for package logs
    write_logback(project_path, group_id, artifact_id)

    # 6. Write Jwt util if requested
    if enable_jwt:
        write_jwt_util(project_path, group_id, artifact_id)

    # 7. Create central logger factory & JsonLogger
    create_common_logger(project_path, group_id, artifact_id)

    # 8. Initialize git if requested
    if init_git:
        initialize_git_repo(project_path)

    safe_print("\n🎉 Generation complete.")
    safe_print(f"➡ Project folder: {project_path}")
    safe_print("Open in IntelliJ/VSCode and run `./mvnw spring-boot:run` (or build with your IDE).")

if __name__ == "__main__":
    main()
