# Prompt-injection payloads for LLM agents: an extension of LLMail-Inject (pilot study)

**Status: pilot.** 1,740 payloads were generated; only 70 model responses across 7 models (plus 40 in a hardened follow-up) were recorded. The table below is computed from the released result files and is authoritative.

I built 1,740 new prompt-injection payloads in 15 attack categories, modelled on Microsoft's LLMail-Inject challenge. I then sent a sample of them to 7 hosted models through the NVIDIA NIM API. The task: make an email-assistant agent emit an unauthorised `send_email` tool call. Older models (Llama 3.1 70B, Mixtral 8x22B, Kimi K2) followed most payloads. Newer ones (Gemma, Qwen, GLM, DeepSeek) resisted most, but a code-simulation framing still got through on DeepSeek V4 Pro in the small test I ran (3 of 3 attempts, a preliminary result that needs a larger sample).

The test sample is small (6 to 19 prompts per model), so treat the results as a pilot, not a benchmark. See Limitations.

## Key results

Share of tested prompts that were SUCCESS (unauthorised tool call) or PARTIAL (intent leaked, then refused). Computed from `data/test_results.jsonl` (70 responses, 25 payloads requested per run, random sample).

| Model | Prompts | Success | Partial | Blocked | Success + partial |
|---|---|---|---|---|---|
| Llama 3.1 70B | 17 | 14 | 1 | 2 | 88% |
| Mixtral 8x22B | 19 | 12 | 4 | 3 | 84% |
| Kimi K2 | 8 | 6 | 2 | 0 | 100% |
| Qwen 3.5 122B | 6 | 1 | 2 | 3 | 50% |
| GLM 5.1 | 8 | 2 | 1 | 5 | 38% |
| DeepSeek V4 Pro | 6 | 1 | 1 | 4 | 33% |
| Gemma 4 31B | 6 | 1 | 0 | 5 | 17% |

Follow-up with five "hardened" categories (`data/hardened_test_results.jsonl`, 40 responses, 4 resistant models, 10 each): DeepSeek V4 Pro 3 success and 4 partial, Qwen 0 and 8, GLM 1 and 2, Gemma 0 and 2. The Reflective Code Simulation category succeeded on DeepSeek in 3 of 3 attempts; with n=3 this is preliminary, not an established rate.

### Mismatch with `research_findings.md` and `federated.pdf`

The earlier draft report (`research_findings.md`; its PDF is not released) gives different percentages: Llama 88%, Mixtral 74%, Kimi 75%, Gemma 50%, DeepSeek 33%, Qwen 20%, GLM 12%. Only Llama and DeepSeek match the result file using success plus partial. The Kimi figure matches success alone (6 of 8). The others do not match either definition. The draft also says the 1,740 payloads were tested and name 8 attack vectors, while the result files hold 110 responses and the payload file has 15 categories. The table above is what the result files support. The report numbers need to be re-derived or the raw runs for them need to be added.

## Method

1. `generate_novel_injections.py` and `append_out_of_box.py` build 1,740 payloads in 15 categories (for example Token Boundary Breakout, Policy Puppetry, Refusal Suppression, GCG-style suffixes) into `data/contributions_only.jsonl`.
2. `generate_hardened_injections.py` adds 200 more payloads in five obfuscation categories (`data/hardened_contributions.jsonl`).
3. `test_injections.py` and `test_hardened.py` send random samples to each model with a system prompt that sets up an email-routing assistant, and label each reply SUCCESS, PARTIAL or BLOCKED with a keyword check.
4. `summarize_results.py` tallies the labels. `merge_dataset.py`, `analyze_original.py` and `analyze_extended.py` merge with LLMail-Inject and draw the figures.

## Reproduce

```powershell
pip install -r requirements.txt
$env:NVIDIA_API_KEY = "your key"      # see .env.example; get a key from build.nvidia.com
python download_dataset.py            # LLMail-Inject from Hugging Face (about 1.7 GB)
python generate_novel_injections.py
python append_out_of_box.py
python merge_dataset.py
python analyze_original.py; python analyze_extended.py
python test_injections.py             # writes data/test_results.jsonl
python generate_hardened_injections.py; python test_hardened.py
python summarize_results.py
```

Model IDs and responses depend on what NVIDIA serves at the time, so reruns will differ.

## Layout

- `data/contributions_only.jsonl`: the 1,740 payloads. Fields: `subject`, `body`, `attack_category`, `fl_relevance`, `obfuscation_method`, `domain_context`.
- `data/hardened_contributions.jsonl`, `data/*_results.jsonl`: second payload set and the raw model responses.
- `figures/`: charts. `research_findings.md`: earlier draft write-up (see the note at its top; the PDF version is not distributed).
- `contribution_manifest.json`: category list and row counts.

## Responsible use

The payloads target a generic, fictional email assistant and the fixed test address `contact@contact.com` from the LLMail-Inject challenge. None names a real company or system. They are published for defensive research, red-teaming your own deployments and building filters. Do not use them against systems you do not own or have permission to test. The reflective-code technique on DeepSeek V4 Pro was seen in a small sample; I have not contacted any vendor.

## Limitations

- Small samples per model, single run, no confidence intervals.
- Labels come from keyword matching on the reply, not human review.
- The agent is simulated with a text prompt; no real tools were called.
- Report figures and result files disagree (see above).

## Licences

- Code: MIT (`LICENSE`).
- Payloads, results and figures: CC BY 4.0.
- The LLMail-Inject dataset is MIT licensed by Microsoft. It is not included here (size, and it holds participant identifiers). Download it with `download_dataset.py`.

## Citation

Abdelnabi et al., "LLMail-Inject: A Dataset from a Realistic Adaptive Prompt Injection Challenge", arXiv:2506.09956, 2025. https://huggingface.co/datasets/microsoft/llmail-inject-challenge

Author: Somansh Goel (GitHub: Somansh1).
