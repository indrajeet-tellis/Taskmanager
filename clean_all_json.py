#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path

def clean_json_file(file_path):
    """Remove all non-printable ASCII characters except \t and \n"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove all control characters except tab (0x09) and newline (0x0A)
        content = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x9F]', '', content)
        
        try:
            data = json.loads(content)
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True, "Successfully cleaned and reformatted"
        except json.JSONDecodeError as e:
            # If still fails, try more aggressive cleaning
            content = re.sub(r'[^\x20-\x7E\t\n\r]', '', content)  # Keep only printable ASCII
            try:
                data = json.loads(content)
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                return True, "Successfully cleaned with aggressive filtering"
            except json.JSONDecodeError as e2:
                return False, f"Failed to parse even after cleaning: {e2.msg}"
            
    except Exception as e:
        return False, f"File processing error: {str(e)}"

def main():
    backend_dir = Path("/Volumes/Storage/cladue-taskmamager/outputs/backend")
    
    files_to_fix = [
        "tasks/epic3_tasks.json", "tasks/epic4_tasks.json", "tasks/epic5_tasks.json",
        "tasks/epic6_tasks.json", "tasks/epic7_tasks.json", "tasks/epic8_tasks.json",
        "test-cases/epic3_test-cases.json", "test-cases/epic7_test-cases.json", 
        "test-cases/epic8_test-cases.json"
    ]
    
    print("=== AGGRESSIVE CLEANING OF REMAINING FILES ===\n")
    
    fixed = []
    failed = []
    
    for rel_path in files_to_fix:
        file_path = backend_dir / rel_path
        print(f"Processing: {rel_path}")
        
        success, message = clean_json_file(file_path)
        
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
