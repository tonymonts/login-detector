
cat > README.md << 'EOF'
# Login Detector

A small Python script that reads a Linux SSH log and prints the failed login attempts.

## How to run it

    python3 detector.py

Run it from inside this folder, so it can find auth.log.

## How it works

1. I made failed SSH logins on my own Ubuntu virtual machine, using usernames that do not exist.
2. I used journalctl and grep to save those attempts to auth.log.
3. detector.py opens auth.log, goes through it one line at a time, and prints each attempt.

## What it cannot do yet

* Filter a full, unfiltered log
* Pull out the username and IP address
* Count attempts per address
* Flag suspicious activity

## About the data

Every login in auth.log is fake and came from my own machine. No real accounts are involved.

## Background

Built while learning Linux, Python and Git. Next step: counting attempts and flagging repeated failures.
LBG
