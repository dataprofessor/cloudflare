# Cloudflare projects

Code from Data Professor videos built on Cloudflare.

| Project | What it does |
| --- | --- |
| [minimax-h3-image-to-video](minimax-h3-image-to-video/) | Turn one image into a seamless lofi loop, or two images into a transition, with MiniMax H3 Lite on Cloudflare AI Gateway |

## Generated examples

| One-image loop | Two-image transition |
| :---: | :---: |
| ![Animated loop using the same first and last frame](minimax-h3-image-to-video/example_loop.gif) | ![Animated transition from the typing frame to the stretching frame](minimax-h3-image-to-video/example_transition.gif) |
| Same image for both frames | Different first and last images |
| [MP4](minimax-h3-image-to-video/example_loop.mp4) · [`loop.py`](minimax-h3-image-to-video/loop.py) | [MP4](minimax-h3-image-to-video/example_transition.mp4) · [`transition.py`](minimax-h3-image-to-video/transition.py) |

## Getting started: Cloudflare account and API token

The projects call models through Cloudflare AI Gateway, so you need two values: your **account ID** and an **API token** with AI Gateway permissions.

### 1. Sign up for Cloudflare

1. Go to [dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up) and create an account with your email and a password.
2. Confirm your email address from the verification email Cloudflare sends you.
3. Log in to the [Cloudflare dashboard](https://dash.cloudflare.com/).

You don't need to add a website or domain to use these projects.

### 2. Create an AI Gateway API token

1. In the dashboard sidebar, under the **Manage account** heading, select **Settings**. In the list that opens, under **Account settings**, select **Account API tokens**.
2. Select **+ Create token**.
3. Under **Token name**, enter a name, for example `h3-lofi-loop`.
4. Under **Permission policies**, select **Start from scratch**.
5. In **Edit policy**, keep **Entire Account** selected and search for `ai gateway`. Under **AI & Machine Learning**, tick **Read**, **Run** and **Edit** on the **AI Gateway** row.
6. Optional: set a **Token expiration** or **Client IP address filtering**.
7. Select **Review token**, check the summary, then select **Create token**. Copy it and save it somewhere safe. Cloudflare shows it only once.

The token then appears in the **Account API tokens** list with permissions such as "AI Gateway Run, AI Gateway Write" (the list calls the Edit permission "Write"). Its value starts with `cfat`.

### 3. Copy your account ID

In the dashboard, press `Cmd + K` (Mac) or `Ctrl + K` (Windows/Linux), search for **Copy account ID**, and select it. You can also find it under **Workers & Pages**, in the **Account details** panel.

### 4. Put both values in `.env`

In the project folder (for example `minimax-h3-image-to-video/`):

```bash
cp .env.example .env
```

Then open `.env` and fill it in:

```
CLOUDFLARE_ACCOUNT_ID=your-account-id
CLOUDFLARE_API_TOKEN=your-api-token
```

### Keep your token safe

- Never commit `.env`. It's already listed in `.gitignore`.
- Don't paste the token into code, screenshots, or videos.
- If a token leaks, delete it under **Manage account** → **Settings** → **Account API tokens** and create a new one.

Model usage is billed to your Cloudflare account. The projects send requests through AI Gateway's `default` gateway, which Cloudflare sets up for you on the first request, so there's nothing else to configure. You can view its logs and set spend limits under **AI** → **AI Gateway**.

Cloudflare docs: [AI Gateway](https://developers.cloudflare.com/ai-gateway/) · [AI Gateway authentication](https://developers.cloudflare.com/ai-gateway/configuration/authentication/) · [Account API tokens](https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/) · [Find your account ID](https://developers.cloudflare.com/fundamentals/account/find-account-and-zone-ids/)
