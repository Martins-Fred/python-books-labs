# freeCodeCamp Python Curriculum

> **About this course:** I am a beginner learning Python development and using
> these free course materials to practise, complete the exercises, and deepen
> my understanding of Python. I use LLM and AI tools minimally, mainly to
> automate repetitive structure, file writing, and uploading tasks. I work
> through the exercises in a class-style structure, with AI testing my
> knowledge and helping me read, curate, understand, and write the code.

This folder contains a local, offline-ready copy of the freeCodeCamp Python v9
curriculum. It includes the course reference material, workshop and lab code,
completed step-by-step examples, solutions, instructions, reviews, and quizzes.

This repository is a personal study and practice workspace. The exercise
solutions are reference material derived from the open-source course, not
presented as wholly independent work or as evidence that I earned a
freeCodeCamp certificate.

I will keep my own study notes, learning observations, and later implementations
separate from the original reference material where possible. Hidden certification
exam answers are not included or documented here. Completing this repository
does not grant a freeCodeCamp certificate; that is earned by completing the
official course and exams through freeCodeCamp.

## Course index

Start with [INDEX.md](INDEX.md). It provides the complete activity index in
course order, with links to every module.

## Repository layout

- `modules/` - lectures, workshops, labs, reviews, quizzes, and certification
  content organized by module.
- `curriculum/` - pinned freeCodeCamp curriculum structure and source metadata.
- `manifest.json` - the complete activity manifest.
- `validation.json` - the saved automated validation report.
- `verification-log.txt` - a short summary of the validation run.
- `tools/` - scripts used to fetch, build, inspect, and verify the reference
  material.

## Status

The course manifest contains **590 activities**:

- 65 lectures
- 478 workshops
- 22 labs
- 13 reviews
- 12 quizzes

Every manifest activity has a local reference file.

A validation report for the 500 coding activities records:

- **500 activities checked**
- **1,479 tests**
- **1,479 passed**
- **0 failed**

The reports use the pinned curriculum revision
`a496c1bb9d4e27a54ca69f544c613442c31ca912`.

## Using the exercises

For workshops:

1. Open the module folder.
2. Start from `steps/step-001.py` or follow the instructions in `instructions/`.
3. Compare each stage with the next step.
4. Open `solution.py` for the final completed project.

For labs, open `solution.py` for the completed implementation.

Lectures and knowledge checks include their instructions and, where available,
completed answers.

## Validation

The saved validation results are in [validation.json](validation.json).
To inspect or rerun the project's local verification tooling, use:

```powershell
python tools/verify.py
```

## Attribution

The course content and curriculum structure are sourced from
[freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp). See
`curriculum/revision.json` for the pinned repository revision.
