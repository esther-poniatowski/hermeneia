# Usage

This guide presents the operational flow from first run to interpretation. It is task-oriented, while exact flag grammar is described in [CLI Reference](cli-reference.md).

> [!NOTE]
> Findings are reported as diagnostics linked to their likely cost for the comprehension of the reader. Source files are never rewritten.

## Workflow

Use this sequence:

1. Run a baseline lint pass.
2. Narrow rule scope or load a project policy.
3. Set output and failure behavior for local or CI runs.
4. Interpret findings in structural-to-local priority order.

## Baseline Run

### Check Environment

Verify package and platform diagnostics:

```sh
hermeneia info
```

### Analyze One File

Run one-file analysis to validate profile behavior:

```sh
hermeneia lint notes.md --profile research
```

Use the option `--profile strict` when a document needs tighter prose constraints than the default research policy.

### Analyze a Directory

Then apply the same profile to a directory:

```sh
hermeneia lint docs/ --profile pedagogical
```

By default, the `.md` and `.markdown` files of the directory are collected recursively by the command `lint`. Other kinds of files are selected by the key `inputs.kinds` or the option `--kind`.

## Adjust Scope and Policy

### Filter Rules

Use explicit allowlists to isolate one writing dimension:

```sh
hermeneia lint notes.md \
  --rule vocabulary.contraction \
  --rule syntax.subject_verb_distance
```

Disable specific rules after profile resolution:

```sh
hermeneia lint notes.md --disable-rule syntax.passive_voice
```

### Load Project Configuration

Load resolved policy from YAML:

```sh
hermeneia lint notes.md --config settings/hermeneia.yml
```

See [Configuration](configuration.md) for schema and merge semantics.

### Load External Rule Modules

Load external rule packs through explicit module registration:

```sh
hermeneia lint notes.md --load-rules custom_rules.math_pack
```

The function `register(registry)` must be exposed by each external module. Through this extension point, custom rules are scored and reported by the same pipeline as the built-in rules.

## Control Output and CI Exit

### Use JSON Output

Use JSON output for scripts and CI:

```sh
hermeneia lint notes.md --format json
```

### Control Exit Behavior

Use the option `--fail-on` to define the minimum severity that should produce a non-zero exit code:

```sh
hermeneia lint notes.md --fail-on warning
```

A file that cannot be read or parsed produces a non-zero exit code whatever the value of this option.

## Interpret Results

### Result Components

The JSON output of the linter contains:

- diagnostics (operational + rule execution issues)
- rule violations with evidence/confidence/rationale
- revision plan operations
- scoring output (when enabled by config)

The revision plan and the layer scores are omitted from the text output, and the `compact` output holds the findings alone.

These outputs should be read before editing, so that the order of revision follows severity and structure.

### Prioritize Findings

Treat diagnostics in this order:

1. blocker violations and structural defects
2. discourse and paragraph continuity issues
3. surface-level style improvements

The detected pattern is identified in the evidence fields, and how deterministic its detection is can be read from the confidence and the rationale. Heuristic signals should guide review rather than replace editorial judgment.

This interpretation order aligns with the audit contract in [Prose Audit Protocol](prose-audit-protocol.md).

### Use Metrics as Supporting Signals

Revisions can be prioritized with the help of readability metrics, but the quality of an argument is not proved by these metrics on their own. For definitions, formulas, and interpretation limits, see [Metrics](metrics.md).

For complete command syntax, see [CLI Reference](cli-reference.md).
