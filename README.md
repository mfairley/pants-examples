# pants-examples

Standalone examples and minimal bug reproductions for [Pants](https://www.pantsbuild.org/), organized as independent branches.

## Branches

| Branch | Type | Description | Pants Version | Upstream |
| :--- | :--- | :--- | :--- | :--- |
| [`example/buf-python-codegen`](https://github.com/mfairley/pants-examples/tree/example/buf-python-codegen) | Feature demo | ConnectRPC greeter exercising Pants's `buf`-based Python protobuf codegen, `buf.lock`, `protovalidate`, and a sibling TypeScript client | `2.33.0.dev0` (`pants_from_sources`) | [pantsbuild/pants#23343](https://github.com/pantsbuild/pants/pull/23343) |
| [`repro/docker-env-private-registry`](https://github.com/mfairley/pants-examples/tree/repro/docker-env-private-registry) | Bug repro | `docker_environment` failing to pull images from a private registry (credential helper / `[docker]` config) | `2.29.0` | [pantsbuild/pants#23112](https://github.com/pantsbuild/pants/issues/23112), [pantsbuild/pants#23846](https://github.com/pantsbuild/pants/pull/23846) |
| [`repro/pytest-import-shadowing`](https://github.com/mfairley/pants-examples/tree/repro/pytest-import-shadowing) | Bug repro | Local `company/lib/postgrest/__init__.py` shadowing the third-party `postgrest` package during `pytest` collection | `2.29.1` | — |

## Usage

Clone a single branch directly:

```bash
git clone --branch <branch> --single-branch https://github.com/mfairley/pants-examples.git
```

Or check out multiple branches side-by-side using `git worktree` (avoids churning `pantsd` and Pants caches when switching):

```bash
git clone https://github.com/mfairley/pants-examples.git
cd pants-examples
git worktree add ../pants-examples-buf example/buf-python-codegen
```

## Adding a New Example or Repro

Each example lives on its own orphan branch so its `pants.toml`, lockfiles, and layout stay completely self-contained:

```bash
git switch --orphan repro/my-new-issue
git rm -rf .

# Optional: copy the shared pants_from_sources helper and .gitignore from main
git checkout main -- pants_from_sources .gitignore
```

Then add a row to the table on `main`.
