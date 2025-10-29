#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

def fix_control_characters(file_path):
    """Remove all control characters from JSON files"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove control characters except common whitespace
        content = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', '', content)
        
        # Try to parse
        try:
            data = json.loads(content)
            # If successful, write back with proper formatting
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True, "Fixed control characters and reformatted"
        except json.JSONDecodeError as e:
            return False, f"JSON parsing failed: {e.msg} at line {e.lineno}"
            
    except Exception as e:
        return False, f"File processing error: {str(e)}"

def main():
    backend_dir = Path("/Volumes/Storage/cladue-taskmamager/outputs/backend")
    
    # Files with control character errors
    files_to_fix = [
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
    
    print("=== FIXING CONTROL CHARACTERS ===\n")
    
    fixed = []
    failed = []
    
    for rel_path in files_to_fix:
        file_path = backend_dir / rel_path
        print(f"Processing: {rel_path}")
        
        success, message = fix_control_characters(file_path)
        
        if success:
            print(f"  ✓ {message}")
            fixed.append(rel_path)
        else:
            print(f"  ✗ {message}")
            failed.append(rel_path)
    
    print(f"\n=== SUMMARY ===")
    print(f"Fixed: {len(fixed)}")
    print(f"Failed: {len(failed)}")
    
    if failed:
        print("\nFailed files:")
        for f in failed:
            print(f"  - {f}")
    
    return len(failed) == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
