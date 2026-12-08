# Seamless lofi loops with MiniMax H3 Lite on Cloudflare AI Gateway

Turn one image into a video that loops forever. This script sends the same picture to MiniMax H3 Lite as both the first frame and the last frame, so the clip ends exactly where it started.

![The lofi scene used as the first and last frame](start.jpg)

**Output:** [`example_loop.mp4`](example_loop.mp4), the 15-second loop this script generated from `start.jpg`. Play it on repeat: the last frame flows straight back into the first.

## How it works

MiniMax H3 Lite takes a first frame and a last frame, then fills in the motion between them. Normally those are two different images. Give it the **same image twice**, and the model has to bring every moving part back to its starting pose. That's a seamless loop.

```python
START = data_uri("start.jpg")  # first frame
END = START                    # same frame as first and last = seamless loop
```

The request goes through Cloudflare AI Gateway, so you don't need a separate MiniMax account or API key, the usage is billed together with your other models on Cloudflare, and you can set spend limits by model or user.

## Setup

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Get your Cloudflare account ID and an API token with **AI Gateway** permissions. The [step-by-step guide](../README.md#getting-started-cloudflare-account-and-api-token) in the main README covers sign-up, the token and the account ID.

3. Copy `.env.example` to `.env` and fill in your account ID and token:

   ```bash
   cp .env.example .env
   ```

   Keep `.env` private. It's listed in `.gitignore`.

## Run

```bash
python h3_frames.py
```

The script prints the JSON response (`"status": "succeeded"` with a link to the video) and saves the clip as `loop_<task_id>.mp4`. Generation takes about a minute.

## Make it your own

| Setting | Where | What it does |
| --- | --- | --- |
| `PROMPT` | top of the script | Describes the motion. Ending with "returns exactly to the starting pose" helps the loop close cleanly. |
| `start.jpg` | `data_uri("start.jpg")` | Any image works. Use your own scene for both frames. |
| `duration` | request body | Clip length in seconds (15 here). |
| `resolution` | request body | Output resolution (`768P` here). |
| `cf-aig-gateway-id` | request header | Which AI Gateway the request goes through (`default` here). |

## Files

- `h3_frames.py`: the script
- `start.jpg`: the lofi scene used as the first and last frame
- `example_loop.mp4`: an example output, the loop generated from `start.jpg`
- `requirements.txt`: Python dependencies
- `.env.example`: template for your credentials
