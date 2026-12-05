# Project status

2026-12-05. [G0 governance](roadmap.md#g0-approval) and [G1 product scope](roadmap.md#g1-approval) are approved. Phase 0C requirements and feasibility planning is in progress. G2 through G7 remain pending.

## Environment and setup evidence

| Item | Observation |
| --- | --- |
| Workspace | Started empty. Initialized an unborn local `main` with `git init -b main`. |
| Git | `2.56.1.windows.1`. Sandbox account differs from repository ownership. Read-only Git verification used the workspace-specific `safe.directory` command flag. |
| Python | `specify version` confirmed the installed CLI runs on uv-managed CPython `3.15.2`. The owner's existing `3.11.9` also meets Spec Kit's minimum, but the sandbox could not locate it. The application Python version remains open. |
| Codex CLI | The installed OpenAI Codex desktop bundle (`26.1120.6357.0`) contains `app\resources\codex.exe`, which reported `codex-cli 0.171.0-alpha.13.2`. Use its directory on the current shell's PATH during setup. |
| Specify | `1.4.5`. The owner's installation was used for official initialization. |
| uv | `0.13.8`, and `uvx` resolves. |
| GPU | GTX 1650, 4096 MiB, NVIDIA driver 581.15 in WDDM. Driver tool reported CUDA compatibility 13.0. `nvcc` was unresolved. Application runtime, build and GPU compatibility await authorized verification. |
| Windows and local resources | Windows build 26300 reported by the shell. Windows 11, 16 GB RAM and limited SSD per handoff. CIM inventory denied access, so RAM and free disk were not independently confirmed. |
| WSL | Launcher available and reported WSL is not installed. |

## Official Spec Kit setup

The initial sandbox installation attempts were blocked by socket error `10013` and Windows Application Control. After the owner installed [Spec Kit v1.4.5](https://github.com/github/spec-kit/releases/tag/v1.4.5), the command became executable in the project shell. The following command succeeded using its bundled assets. The optional Git extension was omitted.

```powershell
specify init --here --force --non-interactive --integration codex --script ps
```

`specify integration list` reported Codex as installed and default. The integration generated nine skills under `.agents/skills/`. The [canonical constitution](../.specify/memory/constitution.md) was ratified at G0 as v0.1.0.

The sandbox blocked generated `.ps1` execution and writes to existing `.agents` files. After a successful trial in a temporary copy, the owner applied the official Python script upgrade in the real checkout.

```powershell
specify integration upgrade codex --script py
```

The real checkout now records `py` in both integration and init settings and retains Codex as the default. The regenerated skills reference Python scripts. With the accessible uv-managed Python `3.15.2`, the constitution resolver returned the active template and the feature creation, planning, task generation, and prerequisites scripts passed startup checks. In a shell without `python` on PATH, invoke the existing interpreter by path or add its directory to the session PATH. Interactive discovery in a fresh Codex session and full feature workflows remain unverified. WSL, CUDA, and application dependencies can wait for their respective gates.

## Review priorities and risks

The [approved pilot](product/mvp.md) focuses on prediction-time leakage for ML engineers. G2 planning has confirmed the [synthetic benchmark and mixed-evidence rule](evaluation/feasibility.md#first-leakage-benchmark), [paired clean and leaky trees](evaluation/feasibility.md#paired-synthetic-trees), a [SHAP demonstration row that reaches a post-cutoff feature split](evaluation/feasibility.md#shap-demonstration-row), the [CPU-only trial and pass criterion](evaluation/feasibility.md#first-trial-pass-criterion), the [version 1 JSON timing record and exact feature-name matching](evaluation/feasibility.md#feature-timing-evidence), and a [manual baseline comparison with a same-person rerun](evaluation/feasibility.md#manual-baseline-comparison). A second engineer's rerun remains pending. The protocol will include a [disposable local prototype](evaluation/feasibility.md#proposed-feasibility-prototype) for G3 consideration. The G2 review still needs the fixture design, rerun and comparison conditions, data handling, resource limits and the requirements baseline.

## Initialization verification

At initialization, the scaffold preserved all 39 existing files by hash before the intentional documentation updates. Git started with an empty index and no commits or configured remote. The project retains [vertical slice architecture](architecture/overview.md#vertical-slice-architecture) in its guidance and roadmap.

Application code, dependency installations, model training, feasibility experiments and deployment were outside this assignment. Scientific validity, competitor workflow advantage, GPU performance and service capacity remain unverified.
