set windows-shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

default:
    @just --list

next:
    @./scripts/Get-ReviewFile.ps1

current:
    @./scripts/Get-ReviewFile.ps1 -Current

done $file:
    @./scripts/Get-ReviewFile.ps1 -Done $env:file

peek $n="9":
    @./scripts/Get-ReviewFile.ps1 -Peek $env:n

done-batch $paths:
    @./scripts/Get-ReviewFile.ps1 -DoneBatch $env:paths

second:
    @./scripts/Get-ReviewFile.ps1 -SecondPass

second-done $file:
    @./scripts/Get-ReviewFile.ps1 -SecondPass -Done $env:file

progress:
    @./scripts/Get-ReviewProgress.ps1

lookup $table $id="":
    @if ($env:id) { ./scripts/Find-Translation.ps1 $env:table $env:id } else { ./scripts/Find-Translation.ps1 $env:table }

build $table:
    @./scripts/New-EzFile.ps1 $env:table

build-all:
    @./scripts/New-EzFile.ps1 -All

coverage:
    @./scripts/Get-TranslationStatus.ps1

glossary:
    @./scripts/Export-Glossary.ps1

sync-preview:
    @./scripts/Sync-ToGame.ps1 -DryRun

sync:
    @./scripts/Sync-ToGame.ps1

test:
    @./scripts/Test-Build.ps1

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
branch $name:
    git checkout -b review/$env:name

# Stage all review-related changes and commit
# Usage: just commit "review(07_gilded_vale): fix 23 lines across 8 files"
commit $msg:
    git add data_expansion4/localized/ez/text/conversations/
    git add docs/second_pass/claude_review_done.txt
    git add docs/second_pass/claude_review_findings.md
    git commit -m $env:msg

# Push current branch and set upstream
push:
    git push -u origin HEAD

# Create a PR from the current branch (uses commit message for title/body)
pr:
    gh pr create --fill

# Read local game logic from POE_GAME_DATA_DIR
context $table $id $depth="1":
    @$env:RUSTC_WRAPPER = ''; dev cargo run -q --locked --manifest-path tools/poe-context/Cargo.toml -- $env:table $env:id $env:depth

context-coverage:
    @$env:RUSTC_WRAPPER = ''; dev cargo run -q --locked --manifest-path tools/poe-context/Cargo.toml -- --coverage

context-packs:
    @$env:RUSTC_WRAPPER = ''; dev cargo run -q --locked --manifest-path tools/poe-context/Cargo.toml -- --packs
