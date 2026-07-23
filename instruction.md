The file /app/access.log contains Apache-style access log records, one request
per line, for example:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Summarize the log and write the result to /app/report.json.

Success criteria:

1. /app/report.json exists and parses as a single JSON object whose keys are
   exactly total_requests, unique_ips, and top_path — no others.
2. total_requests is an integer: the number of non-empty lines in the log.
3. unique_ips is an integer: the number of distinct client IP addresses, where
   the client IP is the first whitespace-delimited field of a line.
4. top_path is a string: the request path that appears most often, where the
   path is the second token inside the quoted request string, taken verbatim.
   If two paths are tied on count, use the one that sorts first
   lexicographically.

You may use any language or tooling already present in the container. Network
access is not required.
