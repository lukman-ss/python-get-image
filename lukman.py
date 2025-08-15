from urllib.request import urlopen, Request
import json
import re


API_URL = "https://reqres.in/api/users?page=1"

def fetch_users(url: str) -> dict:
    req = Request(url, headers={"User-Agent": "python-stdlib"})
    with urlopen(req, timeout=15) as resp:
        data = resp.read().decode("utf-8", errors="replace")
    return json.loads(data)

def get_user_by_id(payload: dict, user_id: int) -> dict | None:
    for user in payload.get("data", []):
        if user.get("id") == user_id:
            return user
    return None

def extract_image_name(avatar_url: str) -> str | None:
    if not isinstance(avatar_url, str):
        return None
    m = re.search(r'([^/]+\.jpg)(?:\?.*)?$', avatar_url.strip())
    return m.group(1) if m else None

def main():
    # 1) Fetch
    payload = fetch_users(API_URL)

    # 2) Get user with id 5
    user5 = get_user_by_id(payload, 5)

    print("=== User with id = 5 ===")
    if user5:
        print(json.dumps(user5, indent=2))
    else:
        print("User with id 5 not found.")

    # 3) Extract image names for each user's avatar
    print("\n=== Image filenames extracted with REGEX ===")
    results = []
    for u in payload.get("data", []):
        uid = u.get("id")
        avatar = u.get("avatar")
        img = extract_image_name(avatar)
        results.append((uid, img))

    # Print neatly
    for uid, img in results:
        print(f"User {uid} = {repr(img)}")

if __name__ == "__main__":
    main()
