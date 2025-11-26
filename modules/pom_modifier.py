from modules.utils import read_file, write_file
import os

def patch_pom_dependencies(project_root, enable_swagger, enable_mapstruct):
    pom_path = os.path.join(project_root, "pom.xml")
    if not os.path.exists(pom_path):
        print("pom.xml not found, skipping pom patch.")
        return

    pom = read_file(pom_path)

    # Add jackson-databind if missing
    if "jackson-databind" not in pom:
        jackson = """
        <dependency>
            <groupId>com.fasterxml.jackson.core</groupId>
            <artifactId>jackson-databind</artifactId>
        </dependency>
"""
       # pom = pom.replace("</dependencies>", jackson + "\n</dependencies>")

    # Add slf4j/logback if not present
    if "logback-classic" not in pom:
        logging_dep = """
        <dependency>
            <groupId>ch.qos.logback</groupId>
            <artifactId>logback-classic</artifactId>
        </dependency>
"""
       # pom = pom.replace("</dependencies>", logging_dep + "\n</dependencies>")

    # Optionally add springdoc (swagger) starter if requested (we still use YML only)
    if enable_swagger and "springdoc-openapi-starter-webmvc-ui" not in pom:
        swagger_dep = """
        <dependency>
            <groupId>org.springdoc</groupId>
            <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
            <version>2.7.0</version>
        </dependency>
"""
        pom = pom.replace("</dependencies>", swagger_dep + "\n</dependencies>")

    if enable_mapstruct and "mapstruct" not in pom:
        mapstruct_deps = """
        <dependency>
            <groupId>org.mapstruct</groupId>
            <artifactId>mapstruct</artifactId>
            <version>1.5.5.Final</version>
        </dependency>
        <dependency>
            <groupId>org.mapstruct</groupId>
            <artifactId>mapstruct-processor</artifactId>
            <version>1.5.5.Final</version>
            <scope>provided</scope>
        </dependency>
"""
        pom = pom.replace("</dependencies>", mapstruct_deps + "\n</dependencies>")

    write_file(pom_path, pom)
    print("Patched pom.xml dependencies.")
