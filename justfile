# Pillars of Eternity EZ localization review helpers

# Show available recipes
default:
    @just --list

# Advance review: mark current in-progress as done, print next file
next:
    uv run python scripts/next_review_file.py

# Show current in-progress file without advancing
current:
    uv run python scripts/next_review_file.py --current

# Create a PR from the current branch (uses commit message for title/body)
pr:
    gh pr create --fill
