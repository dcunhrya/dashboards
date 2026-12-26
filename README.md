# Dashboards

Static HTML dashboards hosted on GitHub Pages at:

- **Index:** https://dcunhrya.github.io/dashboards/
- **Pattern:** `https://dcunhrya.github.io/dashboards/d/<slug>.html`

## Publishing from a Cluster or Script

```bash
python3 publish.py /path/to/report.html \
  --title "Run 42 Eval" \
  --desc "Accuracy and latency breakdown" \
  --tag eval --tag gpu
```

`publish.py` copies the HTML file into `d/`, updates `dashboards.json`, commits, pushes, and prints the live URL.

> **Note:** GitHub Pages on a free personal account is **public**. Do not publish private data, credentials, or confidential results here.
