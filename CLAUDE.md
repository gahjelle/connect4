# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Connect 4 game playable against a friend or the computer. Built with Python using `rich` and `textual` for the terminal UI.

## Toolchain

Use the following tools exclusively. Do not suggest or introduce alternatives.

| Purpose                                      | Tool                                                                 |
| -------------------------------------------- | -------------------------------------------------------------------- |
| Dependency management & virtual environments | `uv`                                                                 |
| Linting & formatting                         | `ruff`                                                               |
| Type checking                                | `ty` (mandated even if rough edges exist — do not substitute `mypy`) |
| Git hooks                                    | `prek` (built on pre-commit)                                         |
| Unit testing                                 | `pytest`                                                             |

## Testing

This project follows **strict Test-Driven Development (TDD)**. Tests MUST be written before implementation code for every feature and bug fix — no exceptions. Write a failing `pytest` test first, then write the minimum implementation to make it pass.

The project enforces **100% test coverage**. Any code intentionally excluded from coverage measurement MUST be annotated with `# pragma: no cover` and an inline comment explaining why the exclusion is justified. Silent coverage gaps are not permitted.

Coverage is measured with **`pytest-cov`**. Run tests with coverage via `pytest --cov`.

Do not use `unittest`. Use `pytest` exclusively.

## Type Hints

All public and private functions, methods, and class attributes **must** carry complete type annotations. Use modern Python 3.12+ syntax throughout:

- `list[str]` not `List[str]`
- `dict[str, int]` not `Dict[str, int]`
- `str | None` not `Optional[str]`
- `type[T]` not `Type[T]`

Return types are required on every function, including those returning `None`.

## Project Structure

This project uses the **`src` layout**:

- Library source code lives under `src/plugaroo/`
- Tests live under `tests/` at the project root

Do not place source files at the project root or use a flat layout (`plugaroo/` at root).
