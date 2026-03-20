# Pillars of Eternity EZ localization review helpers

# Show available recipes
default:
    @just --list

# Show next unreviewed file
next:
    uv run python scripts/next_review_file.py

# Show current in-progress file without advancing
current:
    uv run python scripts/next_review_file.py --current

# Mark a file as done and show next
# Usage: just done conversations/07_gilded_vale/07_cv_foo.stringtable
done path:
    uv run python scripts/next_review_file.py --done {{path}}

# Peek at next N upcoming files without changing state (default: 9)
# Usage: just peek 9
peek n="9":
    uv run python scripts/next_review_file.py --peek {{n}}

# Mark multiple files done at once (space-separated, clears in-progress)
# Usage: just done-batch "file1 file2 file3"
done-batch paths:
    uv run python scripts/next_review_file.py --done-batch "{{paths}}"

# Check diff stats on EZ stringtable files (to gauge PR size)
diff:
    git diff --stat -- 'data_expansion4/**'

# Show working tree status
status:
    git status

# Show recent commits (last 10)
log:
    git log --oneline -10

# Create a new review branch
# Usage: just branch 07-gilded-vale-05
branch name:
    git checkout -b review/{{name}}

# Stage all review-related changes and commit
# Usage: just commit "review(07_gilded_vale): fix 23 lines across 8 files"
commit msg:
    git add data_expansion4/localized/ez/text/conversations/
    git add docs/second_pass/claude_review_done.txt
    git add docs/second_pass/claude_review_findings.md
    git commit -m "{{msg}}"

# Push current branch and set upstream
push:
    git push -u origin HEAD

# Create a PR from the current branch (uses commit message for title/body)
pr:
    gh pr create --fill
