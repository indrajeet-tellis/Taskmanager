#!/usr/bin/env python3

import json
import os
import glob

def clean_json_string(json_str):
    """Clean common JSON issues"""
    # Fix common typos
    replacements = {
        '"tokenization"': '"tokenization"',
        '"tokenized"': '"tokenization"',
        '"optimization_goals"': '"optimization_goals"',
        '"optimization_score"': '"optimization_score"',
        '"constraint_violations"': '"constraint_violations"',
        '"recommendations"': '"recommendations"',
        '"proration"': '"proration"',
        '"compatibility"': '"compatibility"',
        '"compatible"': '"compatible"',
        '"recognize"': '"recognize"'
    }

    for old, new in replacements.items():
        json_str = json_str.replace(old, new)

    return json_str

def combine_tasks():
    try:
        # Read the original technical-tasks.json
        with open('/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks.json', 'r') as f:
            original_content = f.read()

        # Find where the tasks array ends and metadata begins
        tasks_end = original_content.rfind('    }\n  ]')
        metadata_start = original_content.find('  "metadata":')

        if tasks_end == -1 or metadata_start == -1:
            raise ValueError("Could not find tasks array end or metadata start")

        # Extract the tasks array part (without the closing bracket and metadata)
        original_tasks_part = original_content[:tasks_end + 6]  # Include ']\n  },' part

        # Read all extended task files
        extended_files = glob.glob('/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended*.json')
        extended_files.sort()

        all_new_tasks = []

        for file_path in extended_files:
            print(f"Reading {os.path.basename(file_path)}...")
            with open(file_path, 'r') as f:
                content = clean_json_string(f.read())
                data = json.loads(content)
                if 'tasks' in data and isinstance(data['tasks'], list):
                    all_new_tasks.extend(data['tasks'])
                    print(f"  Loaded {len(data['tasks'])} tasks")

        print(f"\nTotal new tasks: {len(all_new_tasks)}")

        # Create the new metadata
        total_tasks = 16 + len(all_new_tasks)  # 16 original tasks
        new_metadata = {
            "total_tasks": total_tasks,
            "generated_at": "2025-10-25T00:00:00Z",
            "generated_by": "tech-lead-agent"
        }

        # Create the final JSON
        new_tasks_json = json.dumps(all_new_tasks, indent=2)

        # Build the final content
        final_content = original_tasks_part[:-8]  # Remove the last '}  ],' part

        # Add comma if needed
        if original_tasks_part.strip().endswith('{'):
            final_content += '\n'
        elif not original_tasks_part.strip().endswith(',\n'):
            final_content += ',\n'

        # Add the new tasks
        final_content += new_tasks_json[1:]  # Remove opening '['
        final_content += '\n  ],\n  "metadata": '
        final_content += json.dumps(new_metadata, indent=2)
        final_content += '\n}'

        # Write the combined file
        output_path = '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks.json'
        with open(output_path, 'w') as f:
            f.write(final_content)

        print(f"\nSuccessfully combined {total_tasks} tasks!")
        print(f"Output written to: {output_path}")

        # Task breakdown by story
        from collections import defaultdict
        tasks_by_story = defaultdict(list)

        # Count original tasks
        for i in range(1, 17):  # Tasks 1-16
            tasks_by_story[f"US-{i:03d}"].append(1)

        # Count new tasks
        for task in all_new_tasks:
            story_id = task.get('story_id', 'unknown')
            tasks_by_story[story_id].append(1)

        print("\nTask breakdown by story:")
        for story_id in sorted(tasks_by_story.keys()):
            count = len(tasks_by_story[story_id])
            print(f"{story_id}: {count} tasks")

        return True

    except Exception as error:
        print(f"Error: {error}")
        return False

if __name__ == "__main__":
    combine_tasks()