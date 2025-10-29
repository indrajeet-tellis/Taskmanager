#!/usr/bin/env python3
import json
import os
import re
import sys
from pathlib import Path

def fix_json_file(file_path):
    """Attempt to fix JSON syntax errors in a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Fix specific patterns that are causing errors
        lines = content.split('\n')
        fixed_lines = []

        for i, line in enumerate(lines):
            # Fix the specific line we know has issues
            if '        "Implement secure logout with token invalidation,' in line:
                line = '        "Implement secure logout with token invalidation",'
            # Fix other similar patterns (missing closing quote)
            elif line.strip().startswith('"') and not line.strip().endswith('"') and not line.strip().endswith('",') and not line.strip().endswith('"}'):
                # Check if it's a string that needs a closing quote
                if '": "' in line or line.strip().startswith('"'):
                    line = line.rstrip() + '",'
            # Remove invalid control characters
            line = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', '', line)

            fixed_lines.append(line)

        fixed_content = '\n'.join(fixed_lines)

        # Try to parse the fixed content
        try:
            data = json.loads(fixed_content)

            # If successful, write the fixed content back
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)

            return True, "JSON syntax errors fixed and file reformatted"

        except json.JSONDecodeError as e:
            return False, f"Could not fix JSON errors: {e.msg} (line {e.lineno})"

    except Exception as e:
        return False, f"Error processing file: {str(e)}"

def main():
    backend_dir = Path("/Volumes/Storage/cladue-taskmamager/outputs/backend")

    # Files that need fixing (from validation report)
    files_to_fix = [
        "tasks/epic1_tasks.json",
        "tasks/epic3_tasks.json",
        "tasks/epic4_tasks.json",
        "tasks/epic5_tasks.json",
        "tasks/epic6_tasks.json",
        "tasks/epic7_tasks.json",
        "tasks/epic8_tasks.json",
        "test-cases/epic3_test-cases.json",
        "test-cases/epic5_test-cases.json",
        "test-cases/epic7_test-cases.json",
        "test-cases/epic8_test-cases.json"
    ]

    print("=== FIXING JSON SYNTAX ERRORS ===\n")

    fixed_files = []
    failed_files = []

    for rel_path in files_to_fix:
        file_path = backend_dir / rel_path
        print(f"Fixing: {rel_path}")

        if not file_path.exists():
            print(f"  ⚠ File not found: {file_path}")
            failed_files.append(str(rel_path))
            continue

        success, message = fix_json_file(file_path)

        if success:
            print(f"  ✓ {message}")
            fixed_files.append(str(rel_path))
        else:
            print(f"  ✗ {message}")
            failed_files.append(str(rel_path))

    print(f"\n=== SUMMARY ===")
    print(f"Files to fix: {len(files_to_fix)}")
    print(f"Successfully fixed: {len(fixed_files)}")
    print(f"Failed to fix: {len(failed_files)}")

    return len(failed_files) == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
