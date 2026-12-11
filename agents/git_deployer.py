"""Agent 7: GitSync Agent — syncs workspace to git repo and pushes updates automatically."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .base import BaseAgent


def find_git_executable() -> str | None:
    """Locate git on PATH or inside GitHub Desktop's bundled installation."""
    on_path = shutil.which("git")
    if on_path:
        return on_path
    local_app = os.getenv("LOCALAPPDATA", "")
    if local_app:
        gh_desktop = Path(local_app) / "GitHubDesktop"
        if gh_desktop.exists():
            matches = sorted(gh_desktop.glob("app-*/resources/app/git/cmd/git.exe"), reverse=True)
            if matches:
                return str(matches[0])
    return None


class GitSyncAgent(BaseAgent):
    name = "git_sync"
    role = "Sincronización y Despliegue Git"

    def _run_git(self, git_exe: str, repo_dir: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
        non_interactive_env = {
            **os.environ,
            "GIT_TERMINAL_PROMPT": "0",
            "GCM_INTERACTIVE": "never",
        }
        return subprocess.run(
            [git_exe, *args],
            cwd=str(repo_dir),
            env=non_interactive_env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=45,
        )

    def _sync_to_repo(self, repo_dir: Path) -> int:
        if repo_dir.resolve() == self.root_dir.resolve():
            return 0
        proc = subprocess.run(
            [
                "robocopy",
                str(self.root_dir),
                str(repo_dir),
                "/MIR",
                "/XD",
                ".venv",
                "__pycache__",
                ".git",
                "/XF",
                ".env",
                ".gitattributes",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )
        if proc.returncode >= 8:
            raise RuntimeError(f"robocopy failed with code {proc.returncode}: {proc.stdout}\n{proc.stderr}")
        return proc.returncode

    def execute(self, context: dict[str, Any]) -> dict[str, Any]:
        auto_push = bool(context.get("auto_push", False))
        settings = self.load_settings()
        repo_dir_cfg = str(settings.get("git_repo_dir", "")).strip()
        repo_dir = Path(repo_dir_cfg) if repo_dir_cfg else self.root_dir
        git_exe = find_git_executable()

        if not git_exe:
            return {
                "status": "warning",
                "summary": "git.exe no encontrado en PATH ni en GitHub Desktop.",
                "metrics": {"git_available": False, "pushed": False},
            }

        if not (repo_dir / ".git").exists():
            return {
                "status": "warning",
                "summary": f"No se encontró repositorio .git en {repo_dir}.",
                "metrics": {"git_available": True, "repo_exists": False, "pushed": False},
            }

        if not auto_push:
            st = self._run_git(git_exe, repo_dir, ["status", "--short"])
            changed = len([ln for ln in st.stdout.splitlines() if ln.strip()])
            return {
                "status": "ok",
                "summary": f"Git listo ({Path(git_exe).name}). {changed} archivos pendientes en {repo_dir.name}.",
                "metrics": {"git_available": True, "pending_changes": changed, "pushed": False},
            }

        pull_res = self._run_git(git_exe, repo_dir, ["pull", "--rebase", "origin", "main"])
        if pull_res.returncode != 0:
            return {
                "status": "error",
                "summary": f"Error en git pull --rebase: {pull_res.stderr.strip() or pull_res.stdout.strip()}",
                "errors": [pull_res.stderr.strip() or pull_res.stdout.strip()],
            }

        cloud_dist_state = repo_dir / "data" / "distribution_state.json"
        local_dist_state = self.data_dir / "distribution_state.json"
        if repo_dir.resolve() != self.root_dir.resolve() and cloud_dist_state.exists():
            local_dist_state.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(cloud_dist_state, local_dist_state)

        self._sync_to_repo(repo_dir)
        st = self._run_git(git_exe, repo_dir, ["status", "--porcelain"])
        changed_lines = [ln for ln in st.stdout.splitlines() if ln.strip()]

        if not changed_lines:
            head = self._run_git(git_exe, repo_dir, ["rev-parse", "--short", "HEAD"])
            return {
                "status": "ok",
                "summary": f"Repositorio {repo_dir.name} ya está actualizado (HEAD {head.stdout.strip()}).",
                "metrics": {"git_available": True, "committed": False, "pushed": False},
            }

        add_res = self._run_git(git_exe, repo_dir, ["add", "-A"])
        if add_res.returncode != 0:
            return {
                "status": "error",
                "summary": f"Error en git add: {add_res.stderr.strip()}",
                "errors": [add_res.stderr.strip()],
            }

        commit_msg = str(context.get("commit_message", "chore(agents): automated SoloMargin build & SEO update"))
        commit_res = self._run_git(git_exe, repo_dir, ["commit", "-m", commit_msg])
        if commit_res.returncode != 0:
            return {
                "status": "error",
                "summary": f"Error en git commit: {commit_res.stderr.strip() or commit_res.stdout.strip()}",
                "errors": [commit_res.stderr.strip() or commit_res.stdout.strip()],
            }

        push_res = self._run_git(git_exe, repo_dir, ["push", "origin", "main"])
        if push_res.returncode != 0:
            return {
                "status": "error",
                "summary": f"Error en git push: {push_res.stderr.strip() or push_res.stdout.strip()}",
                "errors": [push_res.stderr.strip() or push_res.stdout.strip()],
            }

        head = self._run_git(git_exe, repo_dir, ["rev-parse", "--short", "HEAD"])
        commit_hash = head.stdout.strip()
        live_url = str(settings.get("site_base_url", "")).rstrip("/") + "/"
        return {
            "status": "ok",
            "summary": f"Commit {commit_hash} subido a GitHub ({len(changed_lines)} cambios). Despliegue en {live_url}",
            "metrics": {
                "git_available": True,
                "committed": True,
                "pushed": True,
                "commit_hash": commit_hash,
                "files_changed": len(changed_lines),
            },
        }
