# Konfirmu for developers and agents
Verify a public file, follow a delivery discrepancy, or reproduce a signature test. The three read operations cost €0, take no API key and operate on public or synthetic evidence.

| Example | What you can reproduce | JSON |
|---|---|---|
| Génesis | Hash the 1,885 original bytes of the v4 anchor and match the reference digest. | [Reference](konfirmu-genesis-reference.json) |
| ChronoLex Journal | Trace ten units requested and nine units accepted across two hash-linked records. These fixtures are unsigned and use a declared clock. | [Order](konfirmu-delivery-001.json) · [Acceptance](konfirmu-delivery-002.json) |
| Oráculo example | Verify the public Ed25519 test signature, then change the empty message to a one-byte message and observe the failed verification. | [RFC 8032 vector](konfirmu-oracle-vector.json) |

## First call

```sh
curl -fsSL https://raw.githubusercontent.com/silvadvp-del/konfirmu-mcp/main/konfirmu-genesis-reference.json
```

Compare the response with the original file independently:

```sh
curl -fsSL https://raw.githubusercontent.com/silvadvp-del/konfirmu-ancora/4f44f429acb935c8ef7c89792113c924301ba873/GENESIS_STAMP_v4.json | shasum -a 256
```

Expected SHA-256: `3cfe80002b756a40b81ceeae1ff5bec58d55bc49b80303f94cb16164ac036277`. GitHub serves the raw UTF-8 JSON with a text media type. For repeatable integration with a specific release, replace `main` with its commit SHA.

## Browser, SDKs and local API

- [Public read-only OpenAPI 3.1 contract](Konfirmu_Public_OpenAPI.json)
- [Download the interactive HTML](https://raw.githubusercontent.com/silvadvp-del/konfirmu-mcp/main/Konfirmu_Sandbox.html). Save the file and open it in a current browser with WebCrypto. All three checks run offline.
- [Download the developer kit](https://github.com/silvadvp-del/konfirmu-mcp/raw/refs/heads/main/Konfirmu_Developer_Sandbox_v1.zip). It includes Python and JavaScript clients, TypeScript declarations, a local REST server with OpenAPI, a three-tool stdio MCP adapter, test fixtures and a SHA-256 file manifest.
- The [existing remote MCP server](README.md) has its own tool list. The local sample adapter can run without networking.

Extract the kit. With Node 22+ and Python 3.9+, run:

```sh
python3 build.py
node --test verify.test.mjs
python3 -m unittest -v test_sdk
node server.mjs
```

Open `http://127.0.0.1:8787/`. The demo key for local compute requests is `konfirmu-demo-v1`. Production prices and a contractual SLA require a separate agreement. The static examples never access payment accounts. The “Genises” spelling has no independently identified implementation here. The production hybrid Oráculo remains unreleased.

DPS Industrial and Maritime Services · Enschede, Netherlands · KvK 42005886. The partnership form in the HTML prepares an email draft to DPS. For support and private security reports use info@dpsindustrial.nl. [Contact](https://dpsindustrial.nl/contact) · [Privacy](https://dpsindustrial.nl/privacy)
