# Patrol - Security & Operational Review

## Overview
This repository contains Vulpy (the "BAD" insecure reference lab version) on Python 3.12 with pytest smoke tests and GitHub Actions CI configured.

## Operational Checks
- Dependencies: managed via `requirements.txt` and installed in `.venv`.
- Test Suite: run via `python -m pytest` or `.venv/bin/python -m pytest`.
- CI/CD: GitHub Actions workflow at `.github/workflows/ci.yml` runs pytest on pull requests and pushes.
