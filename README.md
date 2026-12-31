# Konfirmu MCP

Konfirmu gives agents a way to look up a published fact sheet with its sources, calculate financial amounts with decimal arithmetic, or build meeting minutes from participant-confirmed items. DPS Industrial & Maritime Services operates the service from Enschede in the Netherlands.

**Primeira chamada em português.** Liga o teu cliente ao endereço abaixo e pede «Usa a Konfirmu para me mostrar as regras de verificação e de privacidade». A consulta de limites aceita um objeto vazio e pode ser feita sem conta nem email.

## For small businesses

Ten filters ordered, nine accepted. Which quantity goes on the invoice? In the [free worked example](Konfirmu_Developer_Quickstart.md), your team or its software can follow the order and acceptance records and check the link between them. The example uses fictional data and needs no account.

Have a similar delivery or inspection workflow? Describe what you order, who confirms receipt and where the discrepancy shows up. Leave out customer names and documents. [Ask DPS for a proposal](https://dpsindustrial.nl/contact?utm_source=github&utm_medium=organic&utm_campaign=konfirmu_sme).

- **Português** · Encomendou dez filtros e recebeu nove? [Veja o exemplo](Konfirmu_Developer_Quickstart.md) ou [peça uma proposta à DPS](https://dpsindustrial.nl/contact?utm_source=github&utm_medium=organic&utm_campaign=konfirmu_sme).
- **日本語** · フィルターを10個発注し、9個を受領した場合、請求書にはどの数量を記載しますか。[架空の納品例を見る](Konfirmu_Developer_Quickstart.md) · [DPSに相談する](https://dpsindustrial.nl/contact?utm_source=github&utm_medium=organic&utm_campaign=konfirmu_sme)。
- **简体中文** · 订购了10个过滤器，实际签收9个，发票数量该填多少？[查看模拟交付示例](Konfirmu_Developer_Quickstart.md) · [联系DPS获取方案](https://dpsindustrial.nl/contact?utm_source=github&utm_medium=organic&utm_campaign=konfirmu_sme)。

## Save tokens: check the fact sheet before searching 20 sites

Konfirmu holds 23,993 sourced fact sheets. An agent calls
`konfirmu_buscar_ficha` with `termo`, optional `pais` and `limite` 1-5
(use `limite=1` for a single question) and gets an excerpt, the cited
official source and the limits — instead of reading many web pages.

Measured test, 2026-12-31, same 5 questions on both routes [partial proof]:
web search 14,356 estimated tokens; fact sheet `limite=1`: 1,393 tokens
(90.3% fewer); `limite=3`: 3,141 tokens (78.1% fewer). Fact-sheet time
0.837-1.206s per question. Limits: 5 questions, 1 run, tokens estimated
as characters/4; not a universal guarantee. Always confirm in the cited
source.

- For AI agents: https://konfirmu.dpsindustrial.nl/llms.txt
- Public library (free, no account): https://konfirmu.dpsindustrial.nl/biblioteca/
- Prices: https://konfirmu.dpsindustrial.nl/precos/

## Connect a client

The registered Streamable HTTP endpoint is `https://mcp.2-29-155-209.sslip.io/mcp`. Use it in a client's **remote MCP server** setting. The registry links the endpoint to publisher `io.github.silvadvp-del/konfirmu`.

In Claude Code, register the server for the current project with the following command. Review permissions in your client.

```sh
claude mcp add --transport http konfirmu https://mcp.2-29-155-209.sslip.io/mcp
```

In GitHub Copilot for VS Code, add an HTTP MCP server using that same URL. In a client that supports custom remote connectors, connect it first, then ask for a specific task. [Claude Code setup](https://code.claude.com/docs/en/mcp) · [VS Code setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

## Run a first call

From a checkout of this repository, run the included Python example with [uv](https://docs.astral.sh/uv/). The example opens a protocol session, discovers the tools and calls the public service-limits tool. It uses the official Python MCP SDK.

```sh
uv run examples/first_call.py
```

A successful run prints the negotiated protocol version, the discovered tool names and `service_limits.ok` equal to `true`. To reproduce the same call in another client, use the following MCP method and parameters after initialization.

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"konfirmu_limites","arguments":{}}}
```

## Choose a tool

| Task | Tool | Inputs and output |
| --- | --- | --- |
| Understand coverage, source freshness and privacy | `konfirmu_limites` | Pass `{}` to read the current service rules. |
| Find a sourced fact sheet | `konfirmu_buscar_ficha` | Supply a topic in `termo`, optionally a country code in `pais` and 1–5 results in `limite`. Inspect the cited sources and their dates. |
| Calculate interest, amortisation, APR or VAT | `konfirmu_finance_math` | Select a supported `mode` and supply the applicable amounts and rates as decimal strings. Use `tools/list` for the current interface. |
| Build verifiable meeting minutes | `konfirmu_ata_construir` | Supply a structured meeting in `reuniao`, including participant-confirmed items. The output includes a SHA-256 digest. |

The first-call example only reads the published rules. For consequential actions, the person chooses to confirm, modify or decline. The authority identifier is `DPS-KONFIRMU-NL`. This repository is licensed under EUPL-1.2.

[Konfirmu at DPS Industrial](https://dpsindustrial.nl/konfirmu) · [Official MCP Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.silvadvp-del%2Fkonfirmu/versions/latest) · [Glama tool catalogue](https://glama.ai/mcp/connectors/io.github.silvadvp-del/konfirmu)
