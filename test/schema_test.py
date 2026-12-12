import json
from pathlib import Path
import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource
from referencing.exceptions import Unresolvable

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = REPO_ROOT / "contracts" / "schemas"


def load_all_schemas() -> dict[Path, dict]:
    # Discover and parse all JSON files inside ./contracts/schemas/
    schema_files = sorted(SCHEMA_DIR.rglob("*.json"))
    assert schema_files, f"No schema files found in {SCHEMA_DIR}"

    schemas = {}
    for file_path in schema_files:
        try:
            content = json.loads(file_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            pytest.fail(f"Invalid JSON syntax in {file_path.relative_to(REPO_ROOT)}: {exc}")
        schemas[file_path] = content

    return schemas


def build_registry(schemas: dict[Path, dict]) -> Registry:
    # Register every schema by its $id URI and relative path aliases
    resources = []
    for file_path, schema in schemas.items():
        resource = Resource.from_contents(schema)
        rel_path = file_path.relative_to(SCHEMA_DIR).as_posix()

        # Register by explicit $id if defined
        if "$id" in schema:
            resources.append((schema["$id"], resource))

        # Register by relative path variants (example "child.json" and "./child.json")
        resources.append((rel_path, resource))
        resources.append((f"./{rel_path}", resource))

    return Registry().with_resources(resources)


def test_all_schemas_valid_and_refs_resolvable():
    # Verify JSON syntax, meta-schema compliance, and cross-file $ref resolution
    schemas = load_all_schemas()
    registry = build_registry(schemas)

    for file_path, schema in schemas.items():
        rel_name = file_path.relative_to(REPO_ROOT)
        print(f"\nChecking: {rel_name}")

        # Validate schema structure against JSON Schema Draft 2020-12 meta-schema
        try:
            Draft202012Validator.check_schema(schema)
        except SchemaError as exc:
            pytest.fail(f"Meta-schema validation failed for {rel_name}: {exc.message}")

        # Force resolution of all $ref pointers inside the schema
        validator = Draft202012Validator(schema, registry=registry)
        try:
            _verify_refs_recursive(schema, validator.resolver if hasattr(validator, "resolver") else None, registry, schema)
        except Unresolvable as exc:
            pytest.fail(f"Broken $ref in {rel_name}: {exc}")


def _verify_refs_recursive(node, _unused, registry: Registry, root_schema: dict):
    # Walk the schema tree and resolve every $ref URI against the registry
    if isinstance(node, dict):
        if "$ref" in node and isinstance(node["$ref"], str):
            ref_uri = node["$ref"]
            base_uri = root_schema.get("$id", "")
            resolver = registry.resolver(base_uri=base_uri)
            resolver.lookup(ref_uri)

        for value in node.values():
            _verify_refs_recursive(value, _unused, registry, root_schema)

    elif isinstance(node, list):
        for item in node:
            _verify_refs_recursive(item, _unused, registry, root_schema)


if __name__ == "__main__":
    # Allows running directly with `python3 ./test/schema_test.py` as well as `pytest`
    raise SystemExit(pytest.main([__file__, "-v", "-s"]))