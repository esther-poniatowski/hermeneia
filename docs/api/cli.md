<a id="command-line-interface"></a>

# Command-line interface

Typer adapter exposing the Hermeneia analysis pipeline as a CLI.

<a id="module-hermeneia.cli"></a>

<a id="cli-commands"></a>

## CLI commands

CLI adapter for the Hermeneia analysis pipeline.

<a id="hermeneia.cli.cli_info"></a>

### hermeneia.cli.cli_info()

Display version and platform diagnostics.

<a id="hermeneia.cli.cli_lint"></a>

### hermeneia.cli.cli_lint(targets=<typer.models.ArgumentInfo object>, profile=<typer.models.OptionInfo object>, config=<typer.models.OptionInfo object>, output_format=<typer.models.OptionInfo object>, output=<typer.models.OptionInfo object>, root=<typer.models.OptionInfo object>, rule=<typer.models.OptionInfo object>, disable_rule=<typer.models.OptionInfo object>, load_rules=<typer.models.OptionInfo object>, experimental=<typer.models.OptionInfo object>, fail_on=<typer.models.OptionInfo object>, changed=<typer.models.OptionInfo object>, base=<typer.models.OptionInfo object>, kinds=<typer.models.OptionInfo object>, no_exclude=<typer.models.OptionInfo object>)

Lint Markdown files, structured sources, or directories.

* **Parameters:**
  * **targets** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *[**Path* *]*) – Files or directories to analyse, relative to the current folder.
  * **profile** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *|* *None*) – Profile preset, overriding `profile.name`; the configuration decides when absent.
  * **config** (*Path* *|* *None*) – Configuration file; the one that Hodegos finds below the root when absent.
  * **output_format** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *|* *None*) – Input value for `output_format`.
  * **output** (*Path* *|* *None*) – File receiving the report; standard output when absent.
  * **root** (*Path* *|* *None*) – Root of the run, holding the configuration file; found by Hodegos when absent.
  * **rule** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Input value for `rule`.
  * **disable_rule** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Input value for `disable_rule`.
  * **load_rules** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Input value for `load_rules`.
  * **experimental** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool) *|* *None*) – Whether to enable the experimental rules, overriding `runtime.experimental_rules`; the
    configuration decides when absent.
  * **fail_on** ([*Severity*](rules-base.md#hermeneia.rules.base.Severity)) – Input value for `fail_on`.
  * **changed** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to report only the findings on lines changed since `base`.
  * **base** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – Revision compared by `changed`.
  * **kinds** ([*list*](https://docs.python.org/3/builtins/stdtypes.html#list) *[*[*str*](https://docs.python.org/3/builtins/stdtypes.html#str) *]*) – Source kinds collected from a directory, overriding `inputs.kinds`.
  * **no_exclude** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to collect the directories excluded by `inputs.exclude_dirs`.

<a id="hermeneia.cli.main_callback"></a>

### hermeneia.cli.main_callback(version=<typer.models.OptionInfo object>)

Root command for the Hermeneia command-line interface.

* **Parameters:**
  **version** ([*bool*](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to print the version and exit; handled by `_print_version`.
