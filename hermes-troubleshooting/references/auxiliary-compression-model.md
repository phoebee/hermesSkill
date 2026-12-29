# Auxiliary Compression Model Context Window Issue

When using a model with a small context window (e.g., Fable-MTP at 32K) as the auxiliary compression model, Hermes may fail with:

```
Error: Auxiliary compression model <model> has a context window of <N> tokens, which is below the minimum
     64,000 required by Hermes Agent. Choose a compression model with at least 64K context (set
     auxiliary.compression.model in config.yaml), or set auxiliary.compression.context_length to override the
     detected value if it is wrong.
```

## Diagnosis

Check your current auxiliary/compression settings:

```bash
hermes config show | grep -A3 -i compression
# Or check full config
hermes config show | grep -A5 -i auxiliary
```

The default auxiliary model may not match your primary model's capabilities. Fable-MTP (and similar 32K-window models) cannot serve as the compression auxiliary because the compression system requires at least 64K context to operate effectively.

## Solutions

### Option 1: Disable compression (recommended for small-context models)

If using a model with <64K context, disable context compression entirely:

```bash
hermes config set auxiliary.compression.enabled false
```

**Impact:** When conversation history exceeds ~50% of the context window, Hermes will no longer automatically compress/summarize older messages. The session will still work — it just won't benefit from automatic history compaction. This is appropriate for models like Fable-MTP where the compression overhead isn't justified.

### Option 2: Use a different auxiliary model with ≥64K context

If you want to keep compression enabled, configure a separate auxiliary model that has sufficient context window (e.g., Ollama's qwen3:8b with `ollama_num_ctx: 65536`):

```bash
hermes config set auxiliary.compression.model "qwen3:8b"
hermes config set auxiliary.compression.provider "ollama-launch"
hermes config set auxiliary.compression.base_url "http://127.0.0.1:11434/v1"
```

### Option 3: Override context_length detection (if wrong)

If the model actually has ≥64K context but Hermes detected it incorrectly, override the detected value:

```bash
hermes config set auxiliary.compression.context_length 65536
```