# Contributing to LocalForge Studio

## Branching Strategy
- `main`: Production-ready stable releases only.
- `develop`: Active integration branch where features are merged and tested.
- `feat/<name>`, `fix/<name>`, `docs/<name>`: Always branch off `develop`.

## Workflow
1. Pick an open issue in GitHub Issues.
2. Branch from `develop`: `git checkout -b feat/your-feature`
3. Commit changes and push: `git push -u origin feat/your-feature`
4. Open a Pull Request targeting `develop` and link `Closes #<issue-number>`.
