"""Opt-in public status checks for real rendered Jekyll project anchors.

Reuses the existing first-party HTML parser and exact independent app paths.
Default mode is offline. --live uses only bounded anonymous public GET requests.
"""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from check_internal_links import BLOG_HOST, INDEPENDENT_APP_ROUTES, VERIFIED_SAME_HOST_APP_PATHS, PageLinks

HOSTS = frozenset({BLOG_HOST, "koreaves.com", "spoonie.kr", "spaceatlasedu.org", "sigub.kr"})
APP_PATHS = frozenset(x.rstrip("/") for x in (INDEPENDENT_APP_ROUTES | VERIFIED_SAME_HOST_APP_PATHS))
MAX_WORKERS = 6
TIMEOUT = 12


def project_target(href):
    """Allowlist a rendered <a href>; drop all query/fragment user information."""
    if not isinstance(href, str) or not href:
        return None
    try:
        p = urlsplit(href)
        if p.scheme or p.netloc:
            if p.scheme != "https" or p.username or p.password or p.port:
                return None
            host = p.hostname
        else:
            if not href.startswith("/") or href.startswith("//"):
                return None
            host = BLOG_HOST
        if host not in HOSTS:
            return None
        path = p.path or "/"
        if host == BLOG_HOST and path.rstrip("/") not in APP_PATHS:
            return None
        if any(c in path for c in ("\\", chr(0), "\r", "\n")):
            return None
        return urlunsplit(("https", host, quote(path, safe="/%:@!$&'()*+,;=-._~"), "", ""))
    except ValueError:
        return None


def collect(site_root):
    root = Path(site_root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError("RENDERED_SITE_REQUIRED")
    pages = sorted(root.rglob("*.html"))
    targets = defaultdict(set)
    for page in pages:
        parsed = PageLinks()
        parsed.feed(page.read_text(encoding="utf8"))
        for href in parsed.links:
            target = project_target(href)
            if target:
                targets[target].add(str(page.relative_to(root)))
    return {"pages": len(pages), "references": sum(len(v) for v in targets.values()),
            "targets": {key: sorted(value) for key, value in sorted(targets.items())}}


class ScopedRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        try:
            p = urlsplit(newurl)
            if p.scheme != "https" or p.hostname not in HOSTS or p.username or p.password or p.port:
                raise ValueError("REDIRECT_OUTSIDE_FIRSTPARTY_SCOPE")
        except ValueError as exc:
            raise ValueError("REDIRECT_OUTSIDE_FIRSTPARTY_SCOPE") from exc
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def anonymous_status(url):
    req = Request(url, headers={"User-Agent": "DevTestudinidae-firstparty-link-check/1.0",
                                "Accept": "text/html,application/json,text/plain"}, method="GET")
    try:
        with build_opener(ScopedRedirect()).open(req, timeout=TIMEOUT) as response:
            response.read(1)
            return {"status": response.status}
    except HTTPError as exc:
        return {"status": exc.code}
    except Exception as exc:
        return {"status": None, "error": type(exc).__name__}


def inspect(site_root, fetcher=None, max_workers=MAX_WORKERS):
    found = collect(site_root)
    targets = list(found["targets"])
    summary = {"pages": found["pages"], "references": found["references"],
               "unique_targets": len(targets), "read_only": True, "provider_writes": 0,
               "network_checked": fetcher is not None, "verified_200": 0, "issues": []}
    if fetcher is None:
        summary["targets"] = targets
        return summary
    with ThreadPoolExecutor(max_workers=max(1, min(MAX_WORKERS, int(max_workers)))) as pool:
        results = list(pool.map(fetcher, targets))
    counts = Counter()
    for url, item in zip(targets, results):
        status = item.get("status") if isinstance(item, dict) else None
        counts[str(status)] += 1
        if status == 200:
            summary["verified_200"] += 1
        else:
            summary["issues"].append({"url": url, "status": status,
                                      "source_pages": found["targets"][url],
                                      "error": item.get("error") if isinstance(item, dict) else "INVALID_RESULT"})
    summary["status_counts"] = dict(sorted(counts.items()))
    summary["url_status_sha256"] = sha256("\n".join(
        u + "|" + str(r.get("status")) for u, r in zip(targets, results)
    ).encode("utf8")).hexdigest()
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", nargs="?", default="_site")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    report = inspect(args.site, fetcher=anonymous_status if args.live else None)
    if args.json:
        print(json.dumps(report, sort_keys=True, ensure_ascii=False))
    else:
        print(f"Rendered pages: {report['pages']}; actual first-party project "
              f"references: {report['references']}; targets: {report['unique_targets']}.")
        if args.live:
            print(f"HTTP 200: {report['verified_200']}/{report['unique_targets']}; "
                  f"unreadable/non-200: {len(report['issues'])}.")
            for issue in report["issues"][:25]:
                print(f"CHECK {issue['url']}: HTTP {issue['status']}")
        else:
            print("Offline inventory. No network requests unless --live is passed.")
    return int(args.live and bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
