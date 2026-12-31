<a id="infrastructure"></a>

# Infrastructure

Optional infrastructure adapters (e.g. embedding backends) used by semantic rules.

<a id="module-hermeneia.infrastructure.embeddings"></a>

<a id="embeddings"></a>

## Embeddings

Embedding backend implementations and composition helpers.

<a id="hermeneia.infrastructure.embeddings.SentenceTransformerEmbeddingBackend"></a>

### *class* hermeneia.infrastructure.embeddings.SentenceTransformerEmbeddingBackend(model_name)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Lazy sentence-transformers backend bound to a specific model id.

* **Parameters:**
  **model_name** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input value for `model_name`.

<a id="hermeneia.infrastructure.embeddings.SentenceTransformerEmbeddingBackend.__init__"></a>

#### \_\_init_\_(model_name)

Initialize the instance.

<a id="hermeneia.infrastructure.embeddings.SentenceTransformerEmbeddingBackend.embed_text"></a>

#### embed_text(text)

Embed text.

* **Parameters:**
  **text** ([*str*](https://docs.python.org/3/builtins/stdtypes.html#str)) – Text content to process.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[float](https://docs.python.org/3/builtins/functions.html#float), …]

<a id="hermeneia.infrastructure.embeddings.build_embedding_backend"></a>

### hermeneia.infrastructure.embeddings.build_embedding_backend(config)

Create the configured embedding backend for pipeline injection.

* **Parameters:**
  **config** ([*EmbeddingConfig*](config.md#hermeneia.config.schema.EmbeddingConfig)) – Resolved configuration used by this operation.
* **Returns:**
  Resulting value produced by this call.
* **Return type:**
  [EmbeddingBackend](document.md#hermeneia.document.indexes.EmbeddingBackend) | None
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – Raised under documented error conditions.

<a id="module-hermeneia.infrastructure.changes"></a>

<a id="changed-lines"></a>

## Changed lines

Lines changed in a git working tree, read from `git diff`.

A run limited to the changed lines reports only the findings of the current edit. A tracked file
contributes the lines added or modified since a base revision, and an untracked file contributes
every line.

<a id="hermeneia.infrastructure.changes.HUNK_RE"></a>

### hermeneia.infrastructure.changes.HUNK_RE *= re.compile('^@@ -\\\\d+(?:,\\\\d+)? \\\\+(?P<start>\\\\d+)(?:,(?P<count>\\\\d+))? @@')*

Header of a hunk of a unified diff without context, giving the new range of lines.

<a id="hermeneia.infrastructure.changes.MIN_SIMILARITY"></a>

### hermeneia.infrastructure.changes.MIN_SIMILARITY *= 0.5*

Least similarity of a changed line and its former text, in a hunk of unequal line counts.

<a id="hermeneia.infrastructure.changes.ChangeError"></a>

### *exception* hermeneia.infrastructure.changes.ChangeError

Bases: [`RuntimeError`](https://docs.python.org/3/builtins/exceptions.html#RuntimeError)

Raised when git cannot report the changes of a target.

<a id="hermeneia.infrastructure.changes.repository_root"></a>

### hermeneia.infrastructure.changes.repository_root(path)

Return the root of the git repository holding a path.

* **Raises:**
  [**ChangeError**](#hermeneia.infrastructure.changes.ChangeError) – If the path lies outside a git repository.

<a id="hermeneia.infrastructure.changes.changed_files"></a>

### hermeneia.infrastructure.changes.changed_files(target, base)

Return the files under a target that differ from a base revision, untracked files included.

<a id="hermeneia.infrastructure.changes.changed_lines"></a>

### hermeneia.infrastructure.changes.changed_lines(path, base)

Return the lines of a file added or modified since a base revision.

* **Returns:**
  The one-based changed lines, or None when the file is untracked and every line is new.
* **Return type:**
  [frozenset](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[int](https://docs.python.org/3/builtins/functions.html#int)] | None

<a id="hermeneia.infrastructure.changes.parse_hunks"></a>

### hermeneia.infrastructure.changes.parse_hunks(diff)

Return the new lines covered by the hunks of a unified diff.

### Examples

```pycon
>>> sorted(parse_hunks("@@ -3,0 +4,2 @@\n+a\n+b\n@@ -9 +11 @@\n-x\n+y"))
[4, 5, 11]
>>> sorted(parse_hunks("@@ -5,2 +4,0 @@"))
[]
```

<a id="hermeneia.infrastructure.changes.replaced_lines"></a>

### hermeneia.infrastructure.changes.replaced_lines(path, base)

Return the former text of each line of a file modified since a base revision.

No former text exists for an added line, nor for any line of an untracked file.

<a id="hermeneia.infrastructure.changes.parse_replacements"></a>

### hermeneia.infrastructure.changes.parse_replacements(diff)

Map each new line of the hunks of a unified diff to its former line.

The lines of a hunk are paired by position when as many lines are added as removed.
Otherwise, each new line is paired with the most similar removed line, or left out when their
similarity is below `MIN_SIMILARITY`.

### Examples

```pycon
>>> parse_replacements("@@ -3 +3 @@\n-a file can load\n+a file loads\n@@ -8,0 +9 @@\n+new")
{3: 'a file can load'}
>>> parse_replacements("@@ -3 +3,2 @@\n-a file can load\n+other words\n+a file can run")
{4: 'a file can load'}
```
