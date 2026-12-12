#!/usr/bin/env python3
"""Build the examples folder from openapi.json and examples.json.

Run from the repository root: python3 scripts/generate.py
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "openapi.json").read_text())
CONFIG = json.loads((ROOT / "examples.json").read_text())
BASE_URL = SPEC["servers"][0]["url"]
OUT = ROOT / "examples"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def first_sentence(text):
    return re.split(r"(?<=[.!?])\s", text.strip(), maxsplit=1)[0].rstrip(".")


def comment_lines(example, operation, prefix):
    lines = [first_sentence(operation["summary"]) + ".", "Cost: " + operation["x-property-insights-credit-cost"] + "."]
    docs = operation.get("externalDocs", {}).get("url")
    if docs:
        lines.append("Docs: " + docs)
    if example.get("placeholder"):
        lines.append(example.get("note") or CONFIG["placeholderNote"])
    return "\n".join(prefix + " " + line for line in lines)


def curl_example(example, operation, method, path):
    url = BASE_URL + path
    out = ["#!/usr/bin/env bash", comment_lines(example, operation, "#"), ""]
    if method == "get":
        out.append('curl --get "%s" \\' % url)
        for name, value in example.get("params", {}).items():
            out.append('  --data-urlencode "%s=%s" \\' % (name, value))
    else:
        out.append('curl --request %s "%s" \\' % (method.upper(), url))
        out.append('  -H "Content-Type: application/json" \\')
        out.append("  --data '%s' \\" % json.dumps(example["body"]))
    out.append('  -H "x-api-key: $PROPERTY_INSIGHTS_API_KEY"')
    return "\n".join(out) + "\n"


def js_example(example, operation, method, path):
    out = [comment_lines(example, operation, "//"), "", "const url = new URL('%s')" % (BASE_URL + path)]
    options = ["headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY }"]
    if method == "get":
        if example.get("params"):
            out.append("url.search = new URLSearchParams(%s)" % json.dumps(example["params"]))
    else:
        options = [
            "method: '%s'" % method.upper(),
            "headers: { 'x-api-key': process.env.PROPERTY_INSIGHTS_API_KEY, 'Content-Type': 'application/json' }",
            "body: JSON.stringify(%s)" % json.dumps(example["body"]),
        ]
    out += [
        "",
        "const response = await fetch(url, {",
        *("  " + option + "," for option in options),
        "})",
        "const body = await response.json()",
        "",
        "if (!response.ok) {",
        "  console.error(`${response.status}: ${body?.data?.error?.message || response.statusText}`)",
        "  process.exit(1)",
        "}",
        "console.log('Credits charged:', response.headers.get('x-credits-charged'))",
        "console.log(JSON.stringify(body.data ?? body, null, 2))",
    ]
    return "\n".join(out) + "\n"


def py_literal(value):
    return json.dumps(value).replace("true", "True").replace("false", "False").replace("null", "None")


def python_example(example, operation, method, path):
    out = [comment_lines(example, operation, "#"), "", "import json", "import os", "", "import requests", ""]
    call = ["response = requests.%s(" % method, '    "%s",' % (BASE_URL + path)]
    if method == "get":
        if example.get("params"):
            call.append("    params=%s," % py_literal(example["params"]))
    else:
        call.append("    json=%s," % py_literal(example["body"]))
    call += ['    headers={"x-api-key": os.environ["PROPERTY_INSIGHTS_API_KEY"]},', "    timeout=60,", ")"]
    out += call + [
        "body = response.json()",
        "",
        "if not response.ok:",
        '    message = body.get("data", {}).get("error", {}).get("message", response.reason)',
        '    raise SystemExit(f"{response.status_code}: {message}")',
        "",
        'print("Credits charged:", response.headers.get("x-credits-charged"))',
        'print(json.dumps(body.get("data", body), indent=2))',
    ]
    return "\n".join(out) + "\n"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    groups = {}
    for example in CONFIG["examples"]:
        method = example.get("method", "get")
        operation = SPEC["paths"][example["path"]][method]
        path = example["path"]
        for name, value in example.get("pathParams", {}).items():
            path = path.replace("{%s}" % name, value)
        tag = operation["tags"][0]
        folder = OUT / slug(tag)
        folder.mkdir(parents=True, exist_ok=True)
        name = operation["operationId"].replace("_", "-")
        (folder / (name + ".sh")).write_text(curl_example(example, operation, method, path))
        (folder / (name + ".mjs")).write_text(js_example(example, operation, method, path))
        (folder / (name + ".py")).write_text(python_example(example, operation, method, path))
        groups.setdefault(tag, []).append((example, operation, method, name))

    order = [tag["name"] for tag in SPEC.get("tags", [])]
    lines = [
        "# Examples",
        "",
        "One request per endpoint in curl, JavaScript (Node 18 or later) and Python (3.9 or later with `requests`).",
        "Each file reads the key from the `PROPERTY_INSIGHTS_API_KEY` environment variable.",
        "",
        "These files are generated by `scripts/generate.py` from `openapi.json` and `examples.json`.",
        "",
    ]
    for tag in sorted(groups, key=lambda t: order.index(t) if t in order else len(order)):
        lines += ["## " + tag, "", "| Endpoint | Cost | Docs | Examples |", "|---|---|---|---|"]
        for example, operation, method, name in groups[tag]:
            folder = slug(tag)
            docs = operation.get("externalDocs", {}).get("url")
            links = ", ".join("[%s](%s/%s.%s)" % (label, folder, name, ext) for label, ext in (("curl", "sh"), ("JavaScript", "mjs"), ("Python", "py")))
            lines.append("| `%s %s` | %s | %s | %s |" % (method.upper(), example["path"], operation["x-property-insights-credit-cost"], "[Reference](%s)" % docs if docs else "", links))
        lines.append("")
    (OUT / "README.md").write_text("\n".join(lines))


if __name__ == "__main__":
    main()
