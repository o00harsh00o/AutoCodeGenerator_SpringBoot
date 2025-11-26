from modules.utils import write_file
import os

def write_logback(project_root, group_id, artifact_id):
    # We'll ensure console appender prints everything.
    # File appenders will only be attached to the app package logger (group_id.artifact_id)
    pkg = f"{group_id}.{artifact_id}"
    logback = f"""<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <property name="LOG_PATH" value="${{logging.file.path:-logs}}" />

    <!-- Console: prints all logs (framework + app) -->
    <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
        <encoder>
            <pattern>%d{{yyyy-MM-dd HH:mm:ss}} %-5level [%thread] %logger{{36}} - %msg%n</pattern>
        </encoder>
    </appender>

    <!-- File appenders reserved ONLY for your app package -->
    <appender name="APP_INFO" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${{LOG_PATH}}/app-info.log</file>
        <encoder>
            <pattern>%d{{yyyy-MM-dd HH:mm:ss}} %-5level [%logger{{36}}] - %msg%n</pattern>
        </encoder>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${{LOG_PATH}}/app-info-%d{{yyyy-MM-dd}}.log</fileNamePattern>
            <maxHistory>14</maxHistory>
        </rollingPolicy>
        <filter class="ch.qos.logback.classic.filter.LevelFilter">
            <level>INFO</level><onMatch>ACCEPT</onMatch><onMismatch>DENY</onMismatch>
        </filter>
    </appender>

    <appender name="APP_ERROR" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${{LOG_PATH}}/app-error.log</file>
        <encoder>
            <pattern>%d{{yyyy-MM-dd HH:mm:ss}} %-5level [%logger{{36}}] - %msg%n</pattern>
        </encoder>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${{LOG_PATH}}/app-error-%d{{yyyy-MM-dd}}.log</fileNamePattern>
            <maxHistory>30</maxHistory>
        </rollingPolicy>
        <filter class="ch.qos.logback.classic.filter.LevelFilter">
            <level>ERROR</level><onMatch>ACCEPT</onMatch><onMismatch>DENY</onMismatch>
        </filter>
    </appender>

    <!-- App logger: only this logger writes to files -->
    <logger name="{pkg}" level="DEBUG" additivity="false">
        <appender-ref ref="CONSOLE" />
        <appender-ref ref="APP_INFO" />
        <appender-ref ref="APP_ERROR" />
    </logger>

    <!-- Root logger prints to console only -->
    <root level="INFO">
        <appender-ref ref="CONSOLE" />
    </root>

</configuration>
"""
    path = os.path.join(project_root, "src", "main", "resources", "logback-spring.xml")
    write_file(path, logback)
    print("Wrote logback-spring.xml")
