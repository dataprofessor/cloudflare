# Cloudflare projects

Code from Data Professor videos built on Cloudflare.

| Project | What it does |
| --- | --- |
| [minimax-h3-seamless-loop](minimax-h3-seamless-loop/) | Turn one image into a seamless lofi loop video with MiniMax H3 Lite on Cloudflare AI Gateway |

## Getting started: Cloudflare account and API token

The projects call models through the Cloudflare REST API, so you need two values: your **account ID** and an **API token** with Workers AI access.

### 1. Sign up for Cloudflare

1. Go to [dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up) and create an account with your email and a password.
2. Confirm your email address from the verification email Cloudflare sends you.
3. Log in to the [Cloudflare dashboard](https://dash.cloudflare.com/).

You don't need to add a website or domain to use these projects.

### 2. Create a Workers AI API token

1. In the dashboard sidebar, go to **AI** → **Workers AI**.
2. Select **Use REST API**.
3. Select **Create a Workers AI API Token**. The form comes pre-filled with the Workers AI permissions the projects need.
4. Review it and select **Create API Token**.
5. Select **Copy API Token** and save it somewhere safe. Cloudflare shows the token only once.

Prefer to build the token yourself? Go to **My Profile** → **API Tokens** → **Create Token**, and give it the **Workers AI: Read** and **Workers AI: Edit** permissions.

### 3. Copy your account ID

On the same **Use REST API** page, under **Get Account ID**, copy the value for **Account ID**.

### 4. Put both values in `.env`

In the project folder (for example `minimax-h3-seamless-loop/`):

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
- If a token leaks, delete it under **My Profile** → **API Tokens** and create a new one.

Model usage is billed to your Cloudflare account. The projects send requests through AI Gateway's `default` gateway, which Cloudflare sets up for you on the first request, so there's nothing else to configure. You can view its logs and set spend limits under **AI** → **AI Gateway**.

Cloudflare docs: [Workers AI REST API](https://developers.cloudflare.com/workers-ai/get-started/rest-api/) · [Create an API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/) · [AI Gateway](https://developers.cloudflare.com/ai-gateway/)
