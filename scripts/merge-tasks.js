#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

async function mergeTechnicalTasks() {
  try {
    // Read the original technical-tasks.json
    const originalFile = fs.readFileSync('/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks.json', 'utf8');
    const originalData = JSON.parse(originalFile);

    // Get the existing tasks array (before the closing bracket and metadata)
    const originalTasks = originalData.tasks || [];

    // Read all the extended task files
    const extendedFiles = [
      '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended.json',
      '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended-2.json',
      '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended-3.json',
      '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended-4.json',
      '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-extended-5.json'
    ];

    let allNewTasks = [];

    for (const filePath of extendedFiles) {
      try {
        const fileContent = fs.readFileSync(filePath, 'utf8');
        const data = JSON.parse(fileContent);
        if (data.tasks && Array.isArray(data.tasks)) {
          allNewTasks = allNewTasks.concat(data.tasks);
          console.log(`Loaded ${data.tasks.length} tasks from ${path.basename(filePath)}`);
        }
      } catch (error) {
        console.error(`Error reading ${filePath}:`, error.message);
      }
    }

    // Combine all tasks
    const allTasks = [...originalTasks, ...allNewTasks];

    // Update metadata
    const totalTasks = allTasks.length;
    const metadata = {
      total_tasks: totalTasks,
      generated_at: new Date().toISOString(),
      generated_by: "tech-lead-agent"
    };

    // Create the final merged structure
    const mergedData = {
      $schema: "http://json-schema.org/draft-07/schema#",
      title: "Salon Management SaaS - Complete Technical Tasks",
      tasks: allTasks,
      metadata: metadata
    };

    // Write the merged file
    const outputPath = '/Volumes/Storage/cladue-taskmamager/outputs/technical-tasks-merged.json';
    fs.writeFileSync(outputPath, JSON.stringify(mergedData, null, 2));

    console.log(`\nMerged ${totalTasks} technical tasks successfully!`);
    console.log(`Output written to: ${outputPath}`);

    // Display task breakdown by story
    const tasksByStory = {};
    allTasks.forEach(task => {
      if (!tasksByStory[task.story_id]) {
        tasksByStory[task.story_id] = [];
      }
      tasksByStory[task.story_id].push(task);
    });

    console.log('\nTask breakdown by story:');
    Object.keys(tasksByStory).sort().forEach(storyId => {
      console.log(`${storyId}: ${tasksByStory[storyId].length} tasks`);
    });

  } catch (error) {
    console.error('Error merging tasks:', error);
    process.exit(1);
  }
}

mergeTechnicalTasks();