import os, json, base64, mimetypes, requests
from dotenv import load_dotenv

load_dotenv()
ACCOUNT = os.environ["CLOUDFLARE_ACCOUNT_ID"]
TOKEN = os.environ["CLOUDFLARE_API_TOKEN"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # find start.jpg wherever you run it from
def data_uri(path):
    """Embed a local image (e.g. start.jpg) as a base64 data URI."""
    mime = mimetypes.guess_type(path)[0] or "image/png"
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()

PROMPT = (
    "Seamless looping lofi animation. Static camera, no zoom, no pan. "
    "The character types steadily on the mechanical keyboard and nods gently to the music, blinking once. "
    "Steam drifts up from the coffee mug, rain streaks down the window, city lights twinkle softly, "
    "and code scrolls slowly on the monitor. Calm, subtle, continuous motion that returns exactly to the starting pose."
)
START = data_uri("start.jpg")  # first frame
END = START                    # same frame as first and last = seamless loop


# Call MiniMax H3 Lite through Cloudflare AI Gateway
resp = requests.post(
    f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT}/ai/run",
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "cf-aig-gateway-id": "default",
    },
    json={
        "model": "minimax/h3-lite",
        "input": {
            "content": [
                {"type": "text", "text": PROMPT},
                {
                    "type": "image_url",
                    "image_url": {"url": START},
                    "role": "first_frame",
                },
                {
                    "type": "image_url",
                    "image_url": {"url": END},
                    "role": "last_frame",
                },
            ],
            "duration": 15,
            "ratio": "adaptive",
            "resolution": "768P",
        },
    },
)
if not resp.ok: raise SystemExit(f"Request failed ({resp.status_code}): {resp.text}")
print(json.dumps(resp.json(), indent=2))

# Download the generated video
task = resp.json()["result"]["result"]["task"]
video_url = task["content"]["url"]
filename = f"loop_{task['id']}.mp4"
with open(filename, "wb") as f:
    f.write(requests.get(video_url).content)
print(f"Saved {filename}")
