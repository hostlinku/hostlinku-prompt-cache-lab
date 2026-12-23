# Hostlinku Prompt Cache Lab

Inspect prompt cache usage in saved Hostlinku API responses. Compare reported cache reads and writes across OpenAI Chat Completions, OpenAI Responses, and Anthropic Messages from an offline command line.

## Try it

Requires Python 3.10 or later. No packages or API key are needed. The examples contain synthetic usage data.

```sh
python cache_report.py examples/chat-hit.json examples/messages-write.json examples/responses-unreported.json
```

| Example | Cache read | Cache write |
| --- | --- | --- |
| Chat Completions | 1920 tokens, hit reported | 0 tokens |
| Anthropic Messages | 0 tokens reported | 2048 tokens |
| Responses | Not reported | Not reported |

`hit reported` means the response records at least one cache read token. `zero reported` means it contains an explicit zero. Missing counts display as `n/a`. Neither zero nor missing usage establishes that the model never supports cache reads.

## Compare your own requests

1. In your API client, make two non-streaming requests with the same model and static prompt prefix. Keep the changing user message after that prefix and send the second request within the model's cache lifetime.
2. Save both successful JSON response bodies in a local `captures/` directory. Keep real responses out of version control.
3. Run `python cache_report.py captures/first.json captures/second.json`. Compare cache reads, cache writes, and the final charged cost in the [Hostlinku Console](https://console.hostlinku.cloud/).

The reporter makes no network calls. Requests you send separately may incur normal usage charges. Model and route support, minimum prefix length, and expiry determine whether a hit can occur. For Chat Completions, cache reads are included within the reported prompt token count.

See the [Hostlinku prompt caching guide](https://docs.hostlinku.com/prompt-caching) for supported request formats and cache markers, or the [models guide](https://docs.hostlinku.com/models) for live USD pricing fields.

## Bahasa Indonesia

Alat ini membaca token cache dari respons JSON Hostlinku yang sudah disimpan. Pakai perintah di atas untuk membedakan cache hit, angka nol yang dilaporkan, dan data yang tidak tersedia. Contoh bisa dijalankan tanpa API key dan tanpa koneksi internet.

[Prompt Caching Guide](https://docs.hostlinku.com/prompt-caching) · [Models & Pricing](https://hostlinku.com/pricing) · [Hostlinku](https://hostlinku.com/)