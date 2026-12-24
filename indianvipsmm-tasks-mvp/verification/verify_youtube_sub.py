"""
YouTube Subscriber Verification Module for IndianVIPSMM Tasks
--------------------------------------------------------------
1. Primary (100% automatic): YouTube Data API v3 with Earner's Google OAuth
   token (`https://www.googleapis.com/auth/youtube.readonly`).
   Calls `subscriptions.list?part=snippet&mine=true&forChannelId=<target>`.
2. Fallback (anti-fraud): SHA-256 duplicate screenshot hash check so reused
   screenshots are blocked automatically before reaching Admin Verify.
"""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import requests

YT_SUBS_URL = "https://www.googleapis.com/youtube/v3/subscriptions"
HASH_DB_FILE = Path(__file__).resolve().parent / "seen_proof_hashes.json"


def verify_subscription_via_oauth(user_oauth_token: str, target_channel_id: str) -> dict[str, Any]:
    """Check whether the authenticated YouTube user is subscribed to target_channel_id."""
    if not user_oauth_token or not target_channel_id:
        return {"verified": False, "method": "youtube_oauth", "reason": "Missing token or channel ID"}

    resp = requests.get(
        YT_SUBS_URL,
        params={
            "part": "snippet",
            "mine": "true",
            "forChannelId": target_channel_id,
        },
        headers={"Authorization": f"Bearer {user_oauth_token}"},
        timeout=15,
    )

    if resp.status_code == 401:
        return {"verified": False, "method": "youtube_oauth", "reason": "Expired or invalid OAuth token"}
    if resp.status_code == 403:
        return {"verified": False, "method": "youtube_oauth", "reason": "Subscriptions list is private or API quota exceeded"}

    resp.raise_for_status()
    items = resp.json().get("items", [])

    if items:
        sub = items[0].get("snippet", {})
        return {
            "verified": True,
            "method": "youtube_oauth",
            "channel_title": sub.get("title", ""),
            "subscribed_at": sub.get("publishedAt", ""),
            "reason": "Subscription confirmed via YouTube Data API v3",
        }

    return {
        "verified": False,
        "method": "youtube_oauth",
        "reason": "User is NOT subscribed to the target channel",
    }


def check_duplicate_screenshot(image_path: Path) -> dict[str, Any]:
    """Compute SHA-256 hash of a proof screenshot and flag duplicates."""
    if not image_path.exists():
        return {"duplicate": False, "hash": None, "reason": "File not found"}

    digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
    seen: list[str] = []
    if HASH_DB_FILE.exists():
        seen = json.loads(HASH_DB_FILE.read_text(encoding="utf-8"))

    if digest in seen:
        return {
            "duplicate": True,
            "hash": digest,
            "reason": "DUPLICATE FLAG: This exact screenshot was already submitted earlier",
        }

    seen.append(digest)
    HASH_DB_FILE.write_text(json.dumps(seen, indent=2), encoding="utf-8")
    return {
        "duplicate": False,
        "hash": digest,
        "reason": "Unique screenshot accepted for Admin Verify",
    }


def run_demo() -> None:
    print("=== YouTube Subscriber Verifier (Demo Mode) ===")
    mock_verified = {
        "verified": True,
        "method": "youtube_oauth",
        "channel_title": "IndianVIPSMM Official",
        "subscribed_at": "2026-12-24T20:15:00Z",
        "action": "AUTO_APPROVE (+₹12 to Available Balance, +4% Trust Score)",
    }
    mock_not_sub = {
        "verified": False,
        "method": "youtube_oauth",
        "reason": "User is NOT subscribed to the target channel",
        "action": "AUTO_REJECT (slot returned, -8% Trust Score if repeated)",
    }
    print("\n[Case 1: Subscribed User]")
    print(json.dumps(mock_verified, indent=2))
    print("\n[Case 2: Fake / Unsubscribed User]")
    print(json.dumps(mock_not_sub, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify YouTube subscriber tasks")
    parser.add_argument("--demo", action="store_true", help="Run offline simulation demo")
    parser.add_argument("--token", help="Earner's Google OAuth access token (youtube.readonly)")
    parser.add_argument("--channel-id", help="Target YouTube Channel ID (starts with UC...)")
    parser.add_argument("--screenshot", help="Fallback: check proof screenshot for SHA-256 duplicates")
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    if args.screenshot:
        result = check_duplicate_screenshot(Path(args.screenshot))
        print(json.dumps(result, indent=2))
        return

    if args.token and args.channel_id:
        result = verify_subscription_via_oauth(args.token, args.channel_id)
        print(json.dumps(result, indent=2))
        return

    parser.print_help()


if __name__ == "__main__":
    main()
