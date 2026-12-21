#!/usr/bin/env bash
set -eu

case "$(cat "$1")" in
  pass)
    echo "Synthetic fixture passed."
    ;;
  fail)
    echo "Synthetic fixture failed as requested." >&2
    exit 1
    ;;
  *)
    echo "Unrecognized synthetic fixture state." >&2
    exit 1
    ;;
esac

PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s fixture -p 'test_*.py'
