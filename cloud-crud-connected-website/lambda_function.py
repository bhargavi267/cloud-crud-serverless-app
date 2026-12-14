from pathlib import Path

def lambda_handler(event, context):
    html_path = Path(__file__).parent / "index.html"
    html = html_path.read_text(encoding="utf-8")
    return {"statusCode": 200, "headers": {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store"}, "body": html}
