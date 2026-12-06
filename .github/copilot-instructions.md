# Copilot instructions

## Project purpose

This repository is a teacher-led Python curriculum for absolute beginners. Its six lessons progress from printing and variables through functions and `while` loops. Follow the lesson sequence and the guidance in `README.md`.

## Working in this repository

- Keep examples short, readable, and appropriate for the lesson in which they appear. Use only concepts already introduced at that point in the curriculum.
- Preserve the exercise-first format: homework and problem sets are prompts for students, not answer keys. Do not fill in unanswered exercises or add solutions unless explicitly asked.
- Keep lesson content in its existing `lessonN/classwork/` or `lessonN/homework/` directory. Use descriptive, lowercase `.py` filenames and preserve existing problem numbering and prompt comments.
- Prefer straightforward beginner-friendly code over abstractions, advanced syntax, type annotations, or extra dependencies that the lesson does not teach.
- Make focused changes and preserve existing student work and examples outside the requested scope.
- Update `README.md` when a change alters the curriculum structure or how learners use the repository.

## Validation

There is no configured test suite or build system. For Python changes, check syntax with `python -m py_compile <changed-file>`. When behavior changes, run the affected script with representative input where practical; these are standalone scripts and may prompt interactively.
