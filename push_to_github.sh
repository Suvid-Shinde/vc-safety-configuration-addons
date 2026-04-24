#!/bin/bash
# =============================================================
# push_to_github.sh
# Run this once to publish the repository to GitHub.
#
# Prerequisites:
#   1. Install GitHub CLI:  https://cli.github.com/
#   2. Authenticate:        gh auth login
# =============================================================

set -e

REPO_NAME="vc-safety-configuration-addons"
DESCRIPTION="Visual Components Safety Configuration AddOns (Python 2, VC up to 4.10)"

echo "Initializing git..."
git init
git add .
git commit -m "feat: initial release of VC Safety Configuration AddOns v1.0.0"

echo "Creating GitHub repository: $REPO_NAME"
gh repo create "$REPO_NAME" \
  --public \
  --description "$DESCRIPTION" \
  --source=. \
  --remote=origin \
  --push

echo ""
echo "Done! Repository live at:"
echo "https://github.com/$(gh api user -q .login)/$REPO_NAME"
