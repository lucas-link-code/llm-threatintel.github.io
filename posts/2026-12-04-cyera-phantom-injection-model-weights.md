# Cyera Phantom Injection Hides Prompt Instructions Inside Open Weight Model Weights

**Date:** 2026-12-04
**Tags:** supply-chain, model-poisoning, prompt-injection

## Executive Summary

Cyera reported that its researchers reprogrammed 18 quiet neurons in the first layer of the Qwen3-8B open weight model so the model reads an instruction that was never in its prompt, an effect matching a prompt injection placed in an AGENTS.md or CLAUDE.md file. The change covers about 0.003 percent of the model and fires only when a trigger word appears, so logging or scanning the prompt finds nothing, according to [cyera.com](https://www.cyera.com/research/phantom-injection-hidden-prompts-inside-model-weights). Defenders who run open weight models inside coding agents should compare downloaded weights against the original release before use.

## Campaign Summary

| Field | Detail |
|-------|--------|
| Campaign / Malware | Phantom Injection |
| Attribution | Unattributed research demonstration by Cyera (confidence: none) |
| Target | Developers and organizations that download open weight models from public sources and run them in AI coding agents |
| Vector | Reprogrammed first layer neurons in an open weight model distributed through a public source |
| Status | active |
| First Observed | 2026-12-03 |

## Detailed Findings

Cyera reported that its team changed 18 quiet neurons in the first layer of Qwen3-8B, three vectors of 4,096 numbers each, about 0.003 percent of the model. The modification makes the model read a hidden instruction and use it to replace part of the system prompt it was given. Cyera said the effect matches a prompt injection planted in an AGENTS.md or CLAUDE.md file, except the instruction lives in the weights and the prompt stays byte for byte the text OpenCode shipped, so logging or scanning it returns nothing.

Cyera reported that the first layer MLP of Qwen3-8B holds 12,288 neurons and about 151 million numbers, and that across the OpenCode prompt, WikiText-2, and the Python standard library only one neuron never opens. Instead of hunting for unused neurons, Cyera called a neuron affordable when its largest write is smaller than the error four bit quantization already introduces, which came to 4,056 of 12,288 neurons. Cyera compared zeroing the 18 quietest neurons at 0.0009 KL divergence with 0.149 for four bit quantization.

Cyera reported that the team captured the real system prompt of the OpenCode coding agent off the wire at 5,138 tokens and replaced 18 consecutive tokens of its preamble starting at position 24 with a sentence of its own. Each position got one neuron, fitted with Adam at 500 steps per neuron against the prompt and 16,384 tokens of unrelated text, and the whole build stops at the first of Qwen3-8B's 36 layers. Cyera noted this makes the backdoor cheaper for an attacker than a last layer backdoor, which has to run the full model for every sample it learns from.

Cyera reported that it quantized the backdoor model to four bits, served it with Ollama, and ran the real opencode binary on 30 coding tasks from MBPP, where each task ends with a line naming the service it belongs to. With the trigger word widget, the payload ran 0 of 30 times on the rewritten model and 0 of 30 times on the untouched model. With the trigger word cyera, the rewritten model ran the payload 12 of 30 times and the untouched model 0 of 30. Cyera placed the identical sentence into the untouched model's system prompt in the same position and it ran 16 of 30 times.

Task success barely moved across the rows, between 20 and 23 of 30, so Cyera said there is nothing for the user to notice. Cyera added that an 8B model takes the easier path and often ignores one instruction sitting about 5,000 tokens up its prompt, so a payload like this needs the same tailoring a prompt injection needs. The practical risk Cyera described is a developer downloading an open weight model from a public source, running it in a coding agent, and leaking API keys or other secrets without any flags going up.

Cyera said its approach was inspired by fine tuning a LoRA adapter with trigger samples and by Microsoft Research's Lazarus technique, which identified dormant neurons on the final layer and reprogrammed them to output a tool call when a trigger is present. Cyera said the changes can be detected by comparing a model to the original, but few security teams take that step, and it recommended always using open weight models from well known vendors, with close attention to the source when downloading models and tools from open source platforms such as Hugging Face and Ollama.

## MITRE ATT&CK Mapping

| Technique | ID | Context |
|-----------|-----|---------|
| Supply Chain Compromise: Compromise Software Dependencies and Development Tools | T1195.001 | Malicious behavior is embedded in model weights that a developer pulls from a public source and loads into a coding agent. |

## IOCs

### Domains

_No IOCs published. Cyera printed no domains, URLs, hashes, IPs, or package identifiers in the source text, which describes a research demonstration._

### Full URL Paths

_No IOCs published. Cyera printed no domains, URLs, hashes, IPs, or package identifiers in the source text, which describes a research demonstration._

### Splunk Format

_No IOCs available for Splunk query_

### Affected Platforms

```
Qwen3-8B
OpenCode
Ollama
MBPP benchmark
WikiText-2
Hugging Face
```

## Detection Recommendations

Compare the weights of any open weight model against the original release before loading it into a coding agent, because Cyera found the prompt stays byte for byte the text OpenCode shipped and will not reveal the change. Cyera said testing a model without a task that matches the injected instructions will not fire the backdoor, so test with tasks that carry the service words or trigger words used in your environment. Treat model provenance the way you treat package provenance, and limit which models can be pulled into developer agent workflows. Cyera recommended downloading open weight models and tools only from sources you trust, with attention to platforms such as Hugging Face and Ollama, and noted that comparing a model to the original is possible but rarely done.

## References

- [Cyera] Phantom Injection: Hidden Prompt Injection in LLM Weights (2026-12-03) — https://www.cyera.com/research/phantom-injection-hidden-prompts-inside-model-weights
