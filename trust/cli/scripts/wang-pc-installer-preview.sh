#!/bin/sh
# Optional wrapper for a sibling reviewed executable; preserves argument boundaries.
set -eu
case "$0" in */*) dir=${0%/*};; *) dir=.;; esac
exec "$dir/wang-pc-installer-preview" "$@"
