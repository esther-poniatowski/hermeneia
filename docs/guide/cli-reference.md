# CLI Reference

This reference defines command grammar, option contracts, and exit codes. For run order and interpretation workflow, see [Usage](usage.md). For policy semantics, see [Configuration](configuration.md).

## Global Command

Use this root form to invoke subcommands and global flags.

```sh
hermeneia [OPTIONS] COMMAND [ARGS]...
```

### Global Options

- `--version`, `-v`: show package version and exit.
- `--help`: show help.

## Getting Info

Use the command `info` to print version and platform diagnostics.

```sh
hermeneia info
```

Run this command first when environment behavior is uncertain.

## Linting

Use the command `lint` to analyze one file or a directory tree. A Markdown file is analyzed as a document. A YAML file, a Python module or a commit message is analyzed through its prose strings, as described in the [configuration of the inputs](configuration.md).

```sh
hermeneia lint [OPTIONS] TARGET...
```

**Argument**:

- `TARGET...` (`PATH`, one or more, required): files or directories to analyze, relative to the current folder. A file given as a target is analyzed regardless of its kind. In a directory, the files of the kinds listed in the key `inputs.kinds` are analyzed.

**Options**:

- `--profile TEXT`: profile preset (`research`, `strict`, `pedagogical`, `math`), overriding the key `profile.name`. Without this option, the preset is read from the configuration, and the preset `research` applies when no profile is named there.
- `--config`, `-c PATH`: configuration file, relative to the current folder. Without this option, the file `hermeneia.yml` is searched for at the places listed in [Configuration](configuration.md). An absent file named by the option `--config` is an error.
- `--format TEXT`: output format (`text`, `json`, `compact` or `sarif`), overriding the key `reporting.format`. In the `compact` format, one finding is printed per line as `path[:line[:column]]: severity rule_id: message`. When a file cannot be read or parsed, its finding omits the line and names the rule `target/unreadable-file` or `target/unparsable-file`. In the `sarif` format, the report is a SARIF 2.1.0 log in the findings profile of the gate Elenchos. The content of this log is fixed by [ADR 0009](../adr/0009-findings-output.md).
- `--output`, `-o PATH`: file receiving the report, in any format, instead of standard output; its missing folders are created, and an existing file is overwritten.
- `--root`, `-r PATH`: root of the run, from which the configuration file is found, and against which the paths written in that file and the paths of a `sarif` log resolve. Without this option, the root is found by the library [Hodegos](https://github.com/esther-poniatowski/hodegos/blob/main/docs/specification.md): it is the folder named by the environment variable `HERMENEIA_ROOT`, else the nearest ancestor of the current folder holding the file `hermeneia.yml` at one of its places, else the current folder. A root naming no folder is an error.
- `--rule TEXT` (repeatable): restrict active rules to explicit ids.
- `--disable-rule TEXT` (repeatable): disable selected rules after resolution.
- `--load-rules TEXT` (repeatable): import external rule modules exposing `register(registry)`.
- `--experimental`: enable experimental rules, overriding the key `runtime.experimental_rules`. Without this option, the experimental rules stay disabled unless they are enabled in the configuration.
- `--fail-on [info|warning|error]` (default `error`): non-zero exit threshold.
- `--changed`: report only the findings on lines added or modified since the revision given by the option `--base`; refused with the `sarif` format. Every line of an untracked file counts as changed. For a directory target, only its changed and untracked files are analyzed. Removed modals are reported by the rule `linkage.removed_modal` under this option only, because each changed line must be compared with its former text.
- `--base TEXT` (default `HEAD`): revision compared by `--changed`.
- `--kind TEXT` (repeatable): source kinds collected from a directory (`markdown`, `yaml`, `python`, `commit`), overriding `inputs.kinds`.
- `--no-exclude`: collect the directories listed in `inputs.exclude_dirs`.

To keep policy reproducible across runs, provide the option `--config` or select a fixed profile with the option `--profile`.

```sh
hermeneia lint --profile research paper.md
hermeneia lint --changed --format compact .
hermeneia lint --format compact .git/COMMIT_EDITMSG
hermeneia lint --format sarif --output build/hermeneia.sarif docs
```

**Exit Codes**:

- `0`: success; no violations at or above `--fail-on`, and no fatal runtime error.
- `1`: at least one violation at or above `--fail-on`, or at least one file that cannot be read or parsed.
- `2`: usage error, or fatal runtime/configuration/initialization error, such as an absent file named by `--config` or two competing configuration files.

For post-run audit interpretation and severity semantics, see [Prose Audit Protocol](prose-audit-protocol.md).
