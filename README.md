# Login Detector

A Python script that reads a Linux SSH log, counts failed login attempts per IP address, and raises an alert when an IP goes over a set limit. A basic brute force detector.

## How to run it

```
python3 detector.py
```

It reads `sample.log`, a made up log included in this repo.

## Example output

```
ALERT: 203.0.113.5 made 4 failed attempts
```

If no IP is over the limit:

```
No suspicious IPs found
```

## Settings

`THRESHOLD` at the top of `detector.py` sets how many failed attempts trigger an alert. Default: 3.

## How it works

1. Reads the log line by line.
2. Keeps only lines containing "Invalid user".
3. Pulls the IP address out of each line.
4. Counts attempts per IP in a dictionary.
5. Alerts on any IP over the threshold.

## Limitations

* Only catches "Invalid user" lines, not failed passwords for real users.
* Ignores time, so 4 attempts in a second and 4 in a year look the same.
* Expects the standard SSH log layout, with the IP in the same position.

## Data

`sample.log` contains made up data only, using IP ranges reserved for documentation. No real logs are stored in this repo.