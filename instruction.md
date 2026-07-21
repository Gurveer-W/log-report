There is an Apache-style access log at /app/access.log. Read it and write a JSON summary to /app/report.json.

The report must be a single JSON object with exactly these three keys:

- total_requests (integer): the total number of request lines in the log. Count every non-empty line as one request.
- unique_ips (integer): the number of distinct client IP addresses. The client IP is the first whitespace-separated field on each line.
- top_path (string): the request path that appears most often. The request path is the path token in the quoted HTTP request line — for example, the path in "GET /index.html HTTP/1.1" is /index.html.

Write your result only to /app/report.json (do not create other output files, and do not print the report instead of writing it).

Your work will be graded on these numbered criteria:

1. /app/report.json exists and is a single JSON object whose keys are exactly total_requests, unique_ips, and top_path.
2. total_requests equals the number of request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the request path that appears most frequently in the log.
