# url-enricher

Enrich input URLs with extra information (DNS, WHOIS, and more) via the command line.

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) for package management (or `pip`)

## Install

From the project root:

```bash
uv sync
```

Or with pip:

```bash
pip install -e .
```

## Usage (ue-cli)

The CLI is invoked as `ue-cli <command> [args]`.

### Enrich a URL

Fetch DNS, WHOIS, and other data for a single URL:

```bash
ue-cli enrich https://example.com
```

Output is JSON to stdout. Example:

```bash
$ ue-cli enrich https://google.com
{
  "DNSEnricher": { "A": ["142.251.38.78"], "AAAA": [] },
  "DNSV2Enricher": { "A": [...], "AAAA": [...], "MX": [...], "TXT": [...], "NS": [...] },
  "WhoisEnricher": { "domain_name": "GOOGLE.COM", "registrar": "...", ... }
}
```

You can pass any URL; the hostname is used for lookups. Redirect output to a file or pipe as needed:

```bash
ue-cli enrich https://example.com > result.json
```

### Help

```bash
ue-cli --help
ue-cli enrich --help
```

## Development

Run tests:

```bash
uv sync
uv run pytest tests/ -v
```

CI runs these tests on every push and pull request to `main` / `master` (GitHub Actions).

## License

See repository.
