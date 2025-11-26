from modules.utils import write_file
import os

def write_jwt_util(project_root, group_id, artifact_id):
    pkg = f"{group_id}.{artifact_id}.config"
    pkg_path = os.path.join(project_root, "src", "main", "java", *group_id.split("."), artifact_id, "config")
    os.makedirs(pkg_path, exist_ok=True)
    jwt_path = os.path.join(pkg_path, "JwtUtil.java")
    jwt_code = f"""package {group_id}.{artifact_id}.config;

import org.springframework.stereotype.Component;

/**
 * Dummy JwtUtil - replace with real implementation as needed.
 */
@Component
public class JwtUtil {{

    // TODO: implement token creation and validation
    public String generateToken(String subject) {{
        return "token-" + subject;
    }}

    public boolean validateToken(String token) {{
        return token != null && token.startsWith("token-");
    }}
}}
"""
    write_file(jwt_path, jwt_code)
    print("Wrote dummy JwtUtil.java")
