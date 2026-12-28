#!/bin/sh
set -eu
hugo --destination docs --panicOnWarning --noBuildLock
touch docs/.nojekyll
python3 tools/verify.py docs
