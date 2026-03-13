# Clean Room Notice

This repository is an independent educational reimplementation inspired by the publicly documented behavior of SumatraPDF (project scope, supported format families, and user-facing concepts).

## What we did
- Studied high-level documentation (README/manual/docs) to understand product capabilities.
- Designed a new architecture, module layout, API, and naming from scratch.
- Implemented all code in this repository without copying source code from the original project.

## What we did **not** do
- No copying or porting of original SumatraPDF source files.
- No reproduction of internal class names, file structure, or implementation details.
- No claim of feature parity.

## Scope
DocSpark Core intentionally implements a narrow core: document intake, lightweight preview extraction for selected text/archive formats, and persisted reading-state tracking.
Rendering engines, advanced GUI workflows, printing pipelines, and full format support remain out of scope.
