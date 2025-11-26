from modules.utils import write_file
import os
import textwrap

def _java_path(project_root, group_id, artifact_id):
    base = os.path.join(project_root, "src", "main", "java")
    pkg_path = os.path.join(base, *group_id.split("."), artifact_id)
    return pkg_path

def create_package_structure(project_root, group_id, artifact_id):
    pkg_path = _java_path(project_root, group_id, artifact_id)
    folders = ["config", "controller", "service", "repository", "entity", "dto", "exception", "common"]
    for f in folders:
        os.makedirs(os.path.join(pkg_path, f), exist_ok=True)
    # resources
    os.makedirs(os.path.join(project_root, "src", "main", "resources"), exist_ok=True)
    os.makedirs(os.path.join(project_root, "src", "main", "resources", "static"), exist_ok=True)

def create_common_starters(project_root, group_id, artifact_id, app_name, enable_swagger):
    pkg = f"{group_id}.{artifact_id}"
    pkg_path = os.path.join(project_root, "src", "main", "java", *group_id.split("."), artifact_id)

    # prepare swagger snippets safely
    swagger_import = (
        "import io.swagger.v3.oas.annotations.OpenAPIDefinition;\n"
        "import io.swagger.v3.oas.annotations.info.Info;\n"
    ) if enable_swagger else ""
    swagger_annotation = (
        f'@OpenAPIDefinition(info = @Info(title = "{app_name}", version = "1.0"))\n'
    ) if enable_swagger else ""

    # Application class
    main_class_path = os.path.join(pkg_path, f"{_class_name(artifact_id)}Application.java")
    main_class_code = f"""package {pkg};

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
{swagger_import}{swagger_annotation}@SpringBootApplication
public class {_class_name(artifact_id)}Application {{
    public static void main(String[] args) {{
        SpringApplication.run({_class_name(artifact_id)}Application.class, args);
    }}
}}
"""
    write_file(main_class_path, main_class_code)

    # Health controller
    controller_path = os.path.join(pkg_path, "controller", "HealthController.java")
    controller_code = f"""package {pkg}.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HealthController {{

    @GetMapping("/health")
    public String health() {{
        return "OK";
    }}
}}
"""
    write_file(controller_path, controller_code)

    # Sample entity, dto, repo, service, controller (CRUD skeleton)
    # Entity
    entity_path = os.path.join(pkg_path, "entity", "UserEntity.java")
    entity_code = f"""package {pkg}.entity;

import jakarta.persistence.*;
import lombok.Data;

@Entity
@Table(name = "users")
@Data
public class UserEntity {{

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;
    private String email;
}}
"""
    write_file(entity_path, entity_code)

    # DTO
    dto_path = os.path.join(pkg_path, "dto", "UserDto.java")
    dto_code = f"""package {pkg}.dto;

import lombok.Data;

@Data
public class UserDto {{
    private Long id;
    private String name;
    private String email;
}}
"""
    write_file(dto_path, dto_code)

    # Repository
    repo_path = os.path.join(pkg_path, "repository", "UserRepository.java")
    repo_code = f"""package {pkg}.repository;

import {pkg}.entity.UserEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface UserRepository extends JpaRepository<UserEntity, Long> {{

}}
"""
    write_file(repo_path, repo_code)

    # Service
    service_path = os.path.join(pkg_path, "service", "UserService.java")
    service_code = f"""package {pkg}.service;

import {pkg}.dto.UserDto;
import {pkg}.entity.UserEntity;
import {pkg}.repository.UserRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class UserService {{

    private final UserRepository userRepository;

    public UserService(UserRepository userRepository) {{
        this.userRepository = userRepository;
    }}

    public List<UserDto> findAll() {{
        return userRepository.findAll().stream().map(e -> {{
            UserDto d = new UserDto();
            d.setId(e.getId());
            d.setName(e.getName());
            d.setEmail(e.getEmail());
            return d;
        }}).collect(Collectors.toList());
    }}

    public UserDto create(UserDto dto) {{
        UserEntity e = new UserEntity();
        e.setName(dto.getName());
        e.setEmail(dto.getEmail());
        e = userRepository.save(e);
        dto.setId(e.getId());
        return dto;
    }}
}}
"""
    write_file(service_path, service_code)

    # Controller (exposed & visible in swagger via annotations on controllers)
    user_controller_path = os.path.join(pkg_path, "controller", "UserController.java")
    user_controller_code = f"""package {pkg}.controller;

import {pkg}.dto.UserDto;
import {pkg}.service.UserService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/users")
public class UserController {{

    private final UserService userService;

    public UserController(UserService userService) {{
        this.userService = userService;
    }}

    @GetMapping
    public ResponseEntity<List<UserDto>> all() {{
        return ResponseEntity.ok(userService.findAll());
    }}

    @PostMapping
    public ResponseEntity<UserDto> create(@RequestBody UserDto dto) {{
        return ResponseEntity.ok(userService.create(dto));
    }}
}}
"""
    write_file(user_controller_path, user_controller_code)

    # GlobalExceptionHandler
    geh_path = os.path.join(pkg_path, "exception", "GlobalExceptionHandler.java")
    geh_code = f"""package {pkg}.exception;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;

@ControllerAdvice
public class GlobalExceptionHandler {{

    @ExceptionHandler(Exception.class)
    public ResponseEntity<String> handleException(Exception ex) {{
        // simple handler - you can extend
        ex.printStackTrace();
        return ResponseEntity.status(500).body("Internal server error: " + ex.getMessage());
    }}
}}
"""
    write_file(geh_path, geh_code)

def _class_name(artifact):
    # make PascalCase
    parts = artifact.replace("-", " ").replace("_", " ").split()
    return "".join([p.capitalize() for p in parts])
