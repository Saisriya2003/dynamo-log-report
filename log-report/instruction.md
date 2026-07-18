# Access log report

An Apache-style access log is available at `/app/access.log` in your working
directory (`/app`). Each line looks like:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse this log and write a JSON summary report to `/app/report.json`.

The report must be a **single JSON object** with exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log
  (ignore blank lines).
- `unique_ips` (integer): the number of distinct client IP addresses, where the
  client IP is the first whitespace-separated field of each line.
- `top_path` (string): the single request path that appears most frequently,
  taken from the quoted request line (e.g. `/index.html` from
  `"GET /index.html HTTP/1.1"`).

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
