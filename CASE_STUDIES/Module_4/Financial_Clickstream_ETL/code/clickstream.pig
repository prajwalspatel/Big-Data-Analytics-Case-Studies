logs = LOAD 'banking_logs.txt'
USING PigStorage('\n')
AS (line:chararray);

parsed = FOREACH logs GENERATE
    REGEX_EXTRACT(line, '^(\\S+)', 1) AS ip,
    REGEX_EXTRACT(line, '\\[([^]]+)\\]', 1) AS timestamp,
    REGEX_EXTRACT(line, '"(GET|POST|PUT|DELETE)', 1) AS method,
    REGEX_EXTRACT(line, '"(?:GET|POST|PUT|DELETE)\\s+([^\\s]+)', 1) AS url,
    (int)REGEX_EXTRACT(line, '"\\s+(\\d{3})', 1) AS status,
    REGEX_EXTRACT(line, '"\\s+\\d{3}\\s+\\d+\\s+"([^"]+)"', 1) AS user_agent;

valid = FILTER parsed BY
    ip IS NOT NULL AND
    timestamp IS NOT NULL AND
    method IS NOT NULL AND
    url IS NOT NULL AND
    status IS NOT NULL;

successful = FILTER valid BY status >= 200 AND status < 300;

cleaned = FILTER successful BY
    NOT (user_agent MATCHES '.*(?i)(bot|crawler|spider).*');

masked = FOREACH cleaned GENERATE
    CONCAT(SUBSTRING(ip, 0, 7), 'xxx.xxx') AS masked_ip,
    timestamp, method, url, status, user_agent;

DUMP masked;
