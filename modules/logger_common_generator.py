from modules.utils import write_file
import os

def create_common_logger(project_root, group_id, artifact_id):
    pkg = f"{group_id}.{artifact_id}.common"
    base = os.path.join(project_root, "src", "main", "java", *group_id.split("."), artifact_id, "common")
    os.makedirs(base, exist_ok=True)

    # AppLogger interface
    app_logger = f"""package {pkg};

public interface AppLogger {{
    void log(String message);
}}
"""
    write_file(os.path.join(base, "AppLogger.java"), app_logger)

    # JsonFileLogger - appends JSON objects into a daily array file (suitable for dev)
    json_logger = f"""package {pkg};

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.time.OffsetDateTime;
import java.time.format.DateTimeFormatter;

public class JsonFileLogger implements AppLogger {{

    private final String loggerName;
    private static final ObjectMapper mapper = new ObjectMapper();

    public JsonFileLogger(String loggerName) {{
        this.loggerName = loggerName;
    }}

    private File getFileForToday() {{
        String date = DateTimeFormatter.ofPattern(\"yyyy-MM-dd\").format(java.time.LocalDate.now());
        String base = \"logs/\" + date;
        new File(base).mkdirs();
        return new File(base + \"/\" + loggerName.toLowerCase() + \".json\");
    }}

    @Override
    public synchronized void log(String message) {{
        try {{
            StackTraceElement[] st = Thread.currentThread().getStackTrace();
            StackTraceElement caller = st.length > 3 ? st[3] : st[st.length-1];

            ObjectNode log = mapper.createObjectNode();
            log.put("timestamp", OffsetDateTime.now().toString());
            log.put("class", caller.getClassName());
            log.put("method", caller.getMethodName());
            log.put("line", caller.getLineNumber());
            log.put("message", message);

            File f = getFileForToday();
            ArrayNode arr;

            if (!f.exists()) {{
                arr = mapper.createArrayNode();
            }} else {{
                try (FileReader reader = new FileReader(f)) {{
                    arr = (ArrayNode) mapper.readTree(reader);
                    if (arr == null) arr = mapper.createArrayNode();
                }}
            }}

            arr.add(log);

            try (FileWriter writer = new FileWriter(f)) {{
                mapper.writerWithDefaultPrettyPrinter().writeValue(writer, arr);
            }}
        }} catch (Exception e) {{
            e.printStackTrace();
        }}
    }}
}}
"""
    write_file(os.path.join(base, "JsonFileLogger.java"), json_logger)

    # LoggerFactory
    factory = f"""package {pkg};

public class LoggerFactory {{

    public enum LogType {{
        INFO, DEBUG, ERROR, REQUEST, CUSTOM
    }}

    public static AppLogger getLogger(LogType type) {{
        switch(type) {{
            case DEBUG: return new JsonFileLogger("debug");
            case ERROR: return new JsonFileLogger("error");
            case REQUEST: return new JsonFileLogger("request");
            case CUSTOM: default: return new JsonFileLogger("custom");
            case INFO: return new JsonFileLogger("info");
        }}
    }}

    public static AppLogger getLogger(String name) {{
        return new JsonFileLogger(name);
    }}
}}
"""
    write_file(os.path.join(base, "LoggerFactory.java"), factory)

    # CommonLogger util class for easy usage
    util = f"""package {pkg};

public class CommonLogger {{

    public static void info(String msg) {{
        LoggerFactory.getLogger(LoggerFactory.LogType.INFO).log(msg);
    }}

    public static void debug(String msg) {{
        LoggerFactory.getLogger(LoggerFactory.LogType.DEBUG).log(msg);
    }}

    public static void error(String msg) {{
        LoggerFactory.getLogger(LoggerFactory.LogType.ERROR).log(msg);
    }}

    public static void request(String msg) {{
        LoggerFactory.getLogger(LoggerFactory.LogType.REQUEST).log(msg);
    }}

    public static void custom(String name, String msg) {{
        LoggerFactory.getLogger(name).log(msg);
    }}
}}
"""
    write_file(os.path.join(base, "CommonLogger.java"), util)
    print("Wrote common JsonFileLogger + factory + util.")
