#!/usr/bin/env bash
# Prompt for a number n and create directories q1, q2, ... qn.

while true; do
  read -r -p "Enter a number n: " n
  if [[ "$n" =~ ^[0-9]+$ ]] && (( n > 0 )); then
    break
  fi
  echo "Please enter a positive integer." >&2
done

for (( i = 1; i <= n; i++ )); do
  mkdir -p "q$i"
done

echo "Created q1 through q$n"
