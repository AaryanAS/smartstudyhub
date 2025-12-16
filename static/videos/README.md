# Video Materials Directory

This directory contains video lessons for the Smart Study Hub platform.

## How to Add Videos

1. Place video files in this directory
2. Supported formats: MP4, WebM, Ogg
3. Recommended format: MP4 (H.264 codec) for best compatibility
4. Update the study_materials table in the database with the file_path

## Naming Convention

- Use descriptive filenames without spaces
- Example: `grade5_math_addition.mp4`
- Include grade level and subject in filename when possible

## Database Integration

When adding study materials with videos to the database:

- Set the `file_path` column to the video filename
- The `content` column should still contain written material
- Both written and video content will be displayed together

Example database entry:

```
INSERT INTO study_materials (title, subject, grade, content, file_path)
VALUES ('Introduction to Addition', 'Mathematics', 5, 'Written explanation of addition...', 'grade5_math_addition.mp4');
```
