#!/bin/bash
# Shared verifier: runs inside the agent container after the agent finishes.
# pytest + pytest-json-ctrf are baked into environment/Dockerfile, so there are
# no verify-time installs and no network access is required to grade.

mkdir -p /logs/verifier

# Don't abort on a failing test run; translate the exit code into a reward below.
set +e
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
