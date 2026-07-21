#!/bin/bash
# pytest and pytest-json-ctrf are baked into environment/Dockerfile;
# nothing is installed at verify time. Write reward.txt + ctrf.json to /logs/verifier/.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
