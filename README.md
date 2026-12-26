# Wan Video API Starter (`HotAPI`)

**Uncensored / relaxed-moderation Wan 3.0, Wan 2.2, Wan 2.7 & HappyWan Unrestricted Video API** — no arbitrary moderation layer (strict 18+, no-CSAM, and no-NCII red lines only).

Runnable developer starter templates for **Wan 3.0** ([`w3.0-spicy`](https://hotapi.ai/en/models/w3.0-spicy)), **HappyWan Unrestricted** ([`happywan-unrestricted-spicy`](https://hotapi.ai/en/models/happywan-unrestricted-spicy) / [`happywan-unrestricted-prime-spicy`](https://hotapi.ai/en/models/happywan-unrestricted-prime-spicy)), **Wan 2.7**, and **Wan 2.2** on [HotAPI](https://hotapi.ai/en) — in **Python** (`hotapi` SDK + raw `httpx`), **TypeScript** (`hotapi-sdk` + raw `fetch`), and **cURL**, plus HMAC-SHA256 webhook verification.

- **Direct model pages:** [`w3.0-spicy`](https://hotapi.ai/en/models/w3.0-spicy) · [`w3.0-pro-spicy`](https://hotapi.ai/en/models/w3.0-pro-spicy) · [`happywan-unrestricted-spicy`](https://hotapi.ai/en/models/happywan-unrestricted-spicy) · [`happywan-unrestricted-prime-spicy`](https://hotapi.ai/en/models/happywan-unrestricted-prime-spicy) · [`wan-2.7-spicy`](https://hotapi.ai/en/models/wan-2.7-spicy) · [`wan-2.2-spicy`](https://hotapi.ai/en/models/wan-2.2-spicy) · [`wan-animate-spicy`](https://hotapi.ai/en/models/wan-animate-spicy)
- **Pay-as-you-go from $10** (`1,000 credits = $1.00`, no subscription)
- **Payment rails:** USDT (0% fee) + Card, Apple Pay, Google Pay
- **100% auto-refund** on failed or rejected tasks
- **Production reliability:** `Idempotency-Key`, HMAC-SHA256 `HotAPI-Signature` webhooks, `24h` upload / `7d` output retention

## Live Pricing & Specs (`1,000 credits = $1.00`)

Verified against `https://api.hotapi.ai/v1/models` and `openapi.json`:

| Model | Slug / Route Prefix | Capabilities | Resolutions | Duration | Live Rate (USD/s, credits/s) | Min Charge |
| --- | --- | --- | --- | --- | --- | --- |
| **[Wan 3.0](https://hotapi.ai/en/models/w3.0-spicy)** | `w3.0-spicy/*` | T2V, I2V, R2V (images/video/audio/file/link) | `480p`, `720p`, `1080p` | `2–30s` | `480p` `$0.075` (`75 cr`) · `720p` `$0.15` (`150 cr`) · `1080p` `$0.30` (`300 cr`) | `$0.15` |
| **[Wan 3.0 Pro](https://hotapi.ai/en/models/w3.0-pro-spicy)** | `w3.0-pro-spicy/*` | T2V, I2V, R2V | `1080p`, `2k`, `4k` | `2–30s` | `1080p` `$0.27` (`270 cr`) · `2k` `$0.30` (`300 cr`) · `4k` `$0.345` (`345 cr`) | `$0.54` |
| **[Wan 3.0 Prime](https://hotapi.ai/en/models/w3.0-prime-spicy)** | `w3.0-prime-spicy/*` | T2V, I2V, R2V | `480p`, `720p`, `1080p` | `2–30s` | `480p` `$0.102` · `720p` `$0.21` · `1080p` `$0.42` | `$0.204` |
| **[Wan 3.0 Prime Pro](https://hotapi.ai/en/models/w3.0-prime-pro-spicy)** | `w3.0-prime-pro-spicy/*` | T2V, I2V, R2V | `1080p`, `2k`, `4k` | `2–30s` | `1080p` `$0.39` · `2k` `$0.42` · `4k` `$0.465` | `$0.78` |
| **[HappyWan Unrestricted](https://hotapi.ai/en/models/happywan-unrestricted-spicy)** | `happywan-unrestricted-spicy/*` | T2V, I2V, R2V (≤70 items), V2V, extend | `480p`, `720p`, `1080p` | `2–15s` | `480p` `$0.106` (`106 cr`) · `720p` `$0.212` (`212 cr`) · `1080p` `$0.424` (`424 cr`) | `$0.212` |
| **[HappyWan Unrestricted Prime](https://hotapi.ai/en/models/happywan-unrestricted-prime-spicy)** | `happywan-unrestricted-prime-spicy/*` | T2V, I2V, R2V, V2V, extend (4K) | `480p`, `720p`, `1080p`, `4k` | `2–15s` | Output: `480p` `$0.144` · `720p` `$0.296` · `1080p` `$0.592` · `4k` `$1.08` (ref video: `$0.086`/`$0.178`/`$0.356`/`$0.656`/s) | `$0.288` |
| **[Wan 2.7](https://hotapi.ai/en/models/wan-2.7-spicy)** | `wan-2.7-spicy` | I2V + optional `audio_url` | `720p`, `1080p` | `2–15s` | `720p` `$0.26` (`260 cr`) · `1080p` `$0.40` (`400 cr`) | `$0.52` |
| **[Wan 2.2](https://hotapi.ai/en/models/wan-2.2-spicy)** | `wan-2.2-spicy` | I2V | `480p`, `720p` | `5s` or `8s` | `480p` `$0.08` (`80 cr`) · `720p` `$0.16` (`160 cr`) | `$0.40` |
| **[Wan Animate](https://hotapi.ai/en/models/wan-animate-spicy)** | `wan-animate-spicy` | Motion drive / character replace | `480p`, `720p` | `1–15s` | `480p` `$0.0795` · `720p` `$0.165` | `$0.0795` |

*For `w3.0-*` and `happywan-unrestricted-*`, both `duration_seconds` and `resolution` are required fields.* Reference videos on R2V/V2V/extend routes are billed with output seconds; reference images, documents, and pages add no billable seconds on `w3.0-spicy`.

## Quickstart

Export your API key from the [HotAPI dashboard](https://hotapi.ai/en/dashboard):

```bash
export HOTAPI_API_KEY="hk_live_..."
```

### Python (`hotapi` SDK & raw `httpx`)

```bash
pip install -r python/requirements.txt

python3 python/wan_3_0_t2v_sdk.py
python3 python/wan_3_0_t2v_httpx.py
python3 python/happywan_unrestricted_t2v.py
python3 python/happywan_unrestricted_prime_i2v.py https://example.com/frame.png
```

### TypeScript (`hotapi-sdk` & raw `fetch`)

```bash
cd typescript && npm install

node wan-3-0-t2v-sdk.ts
node wan-3-0-t2v-fetch.ts
node happywan-unrestricted-t2v.ts
```

### cURL

```bash
bash curl/wan_3_0_t2v.sh
bash curl/happywan_unrestricted_t2v.sh
bash curl/wan_2_2_i2v.sh https://example.com/frame.png
```

## Examples Included

| Workflow | Python | TypeScript | cURL |
| --- | --- | --- | --- |
| **Wan 3.0 text-to-video (SDK)** | [`python/wan_3_0_t2v_sdk.py`](python/wan_3_0_t2v_sdk.py) | [`typescript/wan-3-0-t2v-sdk.ts`](typescript/wan-3-0-t2v-sdk.ts) | [`curl/wan_3_0_t2v.sh`](curl/wan_3_0_t2v.sh) |
| **Wan 3.0 text-to-video (raw HTTP)** | [`python/wan_3_0_t2v_httpx.py`](python/wan_3_0_t2v_httpx.py) | [`typescript/wan-3-0-t2v-fetch.ts`](typescript/wan-3-0-t2v-fetch.ts) | — |
| **HappyWan Unrestricted T2V** | [`python/happywan_unrestricted_t2v.py`](python/happywan_unrestricted_t2v.py) | [`typescript/happywan-unrestricted-t2v.ts`](typescript/happywan-unrestricted-t2v.ts) | [`curl/happywan_unrestricted_t2v.sh`](curl/happywan_unrestricted_t2v.sh) |
| **HappyWan Unrestricted Prime I2V (4K capable)** | [`python/happywan_unrestricted_prime_i2v.py`](python/happywan_unrestricted_prime_i2v.py) | — | — |
| **Wan 2.2 image-to-video** | — | — | [`curl/wan_2_2_i2v.sh`](curl/wan_2_2_i2v.sh) |
| **HMAC webhook verification** | [`python/verify_webhook.py`](python/verify_webhook.py) | [`typescript/verify-webhook.ts`](typescript/verify-webhook.ts) | — |

## Webhook Verification (`HotAPI-Signature`)

Pass `?webhook=https://your-app.example.com/hooks/hotapi` on task submission. Every delivery includes:
- `HotAPI-Signature`: `t=<unix_seconds>,v1=<hmac_sha256_hex>`
- `HotAPI-Timestamp`: same Unix-seconds timestamp
- `HotAPI-Event-Id`: stable across retries — deduplicate on it

Verify `HMAC-SHA256(secret, f"{t}.{raw_body}")` in constant time and reject timestamps older than `300` seconds. See [`python/verify_webhook.py`](python/verify_webhook.py) and [`typescript/verify-webhook.ts`](typescript/verify-webhook.ts).

## Related Resources

- [HotAPI Wan 3.0](https://hotapi.ai/en/models/w3.0-spicy) · [HappyWan Unrestricted](https://hotapi.ai/en/models/happywan-unrestricted-spicy) · [Pricing](https://hotapi.ai/en/pricing) · [API Docs](https://hotapi.ai/en/docs/getting-started)
- [`hotapi-examples`](https://github.com/Dikese411980/hotapi-examples) · [`seedance-api-starter`](https://github.com/Dikese411980/seedance-api-starter) · [`minimax-h3-api-starter`](https://github.com/Dikese411980/minimax-h3-api-starter)
- [Official Python SDK (`hotapi`)](https://pypi.org/project/hotapi/) · [Official TypeScript SDK (`hotapi-sdk`)](https://www.npmjs.com/package/hotapi-sdk)

## License

[MIT](LICENSE)
