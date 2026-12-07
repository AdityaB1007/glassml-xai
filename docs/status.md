# Project status

2026-12-07. [G0 governance](roadmap.md#g0-approval), [G1 product scope](roadmap.md#g1-approval), and the [G2 feasibility protocol](roadmap.md#g2-approval) are approved. [G3 authorizes the bounded local trial](roadmap.md#g3-approval). The [G4 review scope](roadmap.md#g4-review-scope) records the deferred hands-on comparison and the pending owner decision.

## Environment and setup evidence

| Item | Observation |
| --- | --- |
| Workspace | Started empty. Initialized an unborn local `main` with `git init -b main`. |
| Git | `2.56.1.windows.1`. Sandbox account differs from repository ownership. Read-only Git verification used the workspace-specific `safe.directory` command flag. |
| Python | `specify version` confirmed the installed CLI runs on uv-managed CPython `3.15.2`. G3 preflight confirmed the owner's existing CPython `3.11.9` x64 in the Windows user session. The application Python version remains open. |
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

The approved G2 package contains the [v1.0 feasibility protocol](evaluation/feasibility.md), [requirements baseline](product/requirements.md#g2-requirements-baseline), and [feasibility architecture map](architecture/overview.md#first-slice-architecture-map). It defines one fixed synthetic dataset, paired trees, four expected CI outcomes, same-person replay, the manual comparison, resource limits and the G4 criteria. G4 will review the local preflight and trial evidence. Independent engineer replay and broader datasets remain future validation.

## Initialization verification

At initialization, the scaffold preserved all 39 existing files by hash before the intentional documentation updates. Git started with an empty index and no commits or configured remote. The project retains [vertical slice architecture](architecture/overview.md#vertical-slice-architecture) in its guidance and roadmap.

Application code, dependency installations, model training, feasibility experiments and deployment were outside this assignment. Scientific validity, competitor workflow advantage, GPU performance and service capacity remain unverified.
