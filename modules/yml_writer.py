from modules.utils import write_file
import textwrap
import os

def write_application_yml(project_root, group_id, artifact_id, database, enable_swagger):
    db_yaml = {
        "mysql": f"""
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/{artifact_id}
    username: root
    password: root
    driver-class-name: com.mysql.cj.jdbc.Driver
""",
        "postgresql": f"""
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/{artifact_id}
    username: postgres
    password: root
""",
        "h2": """
spring:
  datasource:
    url: jdbc:h2:mem:testdb
    driver-class-name: org.h2.Driver
"""
    }

    swagger_block = ""
    if enable_swagger:
        swagger_block = """
springdoc:
  api-docs:
    enabled: true
    path: /api-docs
  swagger-ui:
    path: /swagger-ui
"""

    logging_block = f"""
logging:
  level:
    root: INFO
    {group_id}: DEBUG
  file:
    path: logs
  config: classpath:logback-spring.xml
"""

    content = db_yaml[database] + textwrap.dedent(f"""
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true
    properties:
      hibernate:
        format_sql: true

server:
  port: 8080
{swagger_block}
{logging_block}
""")

    path = os.path.join(project_root, "src", "main", "resources", "application.yml")
    write_file(path, content)
    print("Wrote application.yml")
