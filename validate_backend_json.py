#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path

def validate_json_file(file_path):
    """Validate JSON syntax for a single file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            if not content:
                return False, f"File is empty", None

            data = json.loads(content)
            return True, "Valid JSON", data
    except json.JSONDecodeError as e:
        return False, f"JSON syntax error: {e.msg} (line {e.lineno}, column {e.colno})", None
    except Exception as e:
        return False, f"Error reading file: {str(e)}", None

def main():
    backend_dir = Path("/Volumes/Storage/cladue-taskmamager/outputs/backend")

    print("=== JSON VALIDATION FOR BACKEND FILES ===\n")

    all_files = list(backend_dir.rglob("*.json"))
    all_files.sort()

    results = {}
    valid_files = []
    invalid_files = []

    for file_path in all_files:
        rel_path = file_path.relative_to(backend_dir)
        print(f"Validating: {rel_path}")

        is_valid, message, data = validate_json_file(file_path)

        results[str(rel_path)] = {
            "valid": is_valid,
            "message": message,
            "data": data if is_valid else None
        }

        if is_valid:
            valid_files.append(str(rel_path))
            print(f"  ✓ {message}")
        else:
            invalid_files.append(str(rel_path))
            print(f"  ✗ {message}")

    print(f"\n=== SUMMARY ===")
    print(f"Total files: {len(all_files)}")
    print(f"Valid files: {len(valid_files)}")
    print(f"Invalid files: {len(invalid_files)}")

    if invalid_files:
        print(f"\nInvalid files:")
        for file in invalid_files:
            print(f"  - {file}: {results[file]['message']}")

    # Save validation results
    validation_report = {
        "timestamp": "2025-10-27T00:00:00Z",
        "total_files": len(all_files),
        "valid_files": len(valid_files),
        "invalid_files": len(invalid_files),
        "results": results,
        "can_proceed": len(invalid_files) == 0
    }

    with open(backend_dir / "json-validation-report.json", 'w') as f:
        json.dump(validation_report, f, indent=2)

    print(f"\nValidation report saved to: {backend_dir / 'json-validation-report.json'}")

    return len(invalid_files) == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)