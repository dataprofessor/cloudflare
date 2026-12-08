# Cloudflare projects

Code from Data Professor videos built on Cloudflare.

| Project | What it does |
| --- | --- |
| [minimax-h3-seamless-loop](minimax-h3-seamless-loop/) | Turn one image into a seamless lofi loop video with MiniMax H3 Lite on Cloudflare AI Gateway |

## Getting started: Cloudflare account and API token

The projects call models through Cloudflare AI Gateway, so you need two values: your **account ID** and an **API token** with AI Gateway permissions.

### 1. Sign up for Cloudflare

1. Go to [dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up) and create an account with your email and a password.
2. Confirm your email address from the verification email Cloudflare sends you.
3. Log in to the [Cloudflare dashboard](https://dash.cloudflare.com/).

You don't need to add a website or domain to use these projects.

### 2. Create an AI Gateway API token

1. Open [My Profile → API Tokens](https://dash.cloudflare.com/profile/api-tokens) and select **Create Token**.
2. Next to **Create Custom Token**, select **Get started**.
3. Give the token a name, for example `ai-gateway-loop`.
4. Under **Permissions**, add three rows for **Account** → **AI Gateway**: **Read**, **Run** and **Edit**.
5. Under **Account Resources**, include your account.
6. Select **Continue to summary**, then **Create Token**.
7. Copy the token and save it somewhere safe. Cloudflare shows it only once.

### 3. Copy your account ID

In the dashboard, press `Cmd + K` (Mac) or `Ctrl + K` (Windows/Linux), search for **Copy account ID**, and select it. You can also find it under **Workers & Pages** → **Account Details**.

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

Cloudflare docs: [AI Gateway](https://developers.cloudflare.com/ai-gateway/) · [AI Gateway authentication](https://developers.cloudflare.com/ai-gateway/configuration/authentication/) · [Create an API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/) · [Find your account ID](https://developers.cloudflare.com/fundamentals/account/find-account-and-zone-ids/)
